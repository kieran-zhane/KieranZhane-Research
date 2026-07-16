# The First Backtest: What Britain's 2021–2024 Energy Crisis Reveals About Climate Stress-Test Credit Rankings

Target journal: Journal of Financial Stability (fallback: Energy Economics)
Manuscript status: G3 working draft, 2026-07-15. All empirical values reproduce from the open pipeline in `code/` (see Data and code availability).

---

## Abstract

Supervisory climate stress tests now inform capital planning and supervisory expectations at the world's largest banks, yet none of their projections has ever been confronted with realised outcomes. We provide the first such backtest. The Bank of England's 2021 Climate Biennial Exploratory Scenario (CBES) published projected changes in cumulative 30-year credit-impairment rates for seven climate-vulnerable sectors under scenarios built on NGFS pathways; months later, the 2021–2024 energy crisis delivered a realised shock with disorderly-transition features: non-domestic gas prices peaked at 2.97 times their 2019 average. Using record-level Insolvency Service data for England and Wales, reconciled exactly to the published official statistics, we compare the CBES sectoral stress ranking with realised excess company insolvencies over 2021Q3–2024Q4. The ranking is inverted: Spearman $\rho = -0.32$ under the official count definition (−0.50 excluding the insolvency-moratorium quarters; −0.64 under a broader count definition), and never positive across all computed variants. Aggregate insolvencies ran 33.4% above a 2019 baseline (12.7–44.8% across baseline choices), concentrated in low-energy-intensity services; food manufacturing and agriculture, among the lowest-projected sectors, suffered the largest excess. With $n = 7$ published sectors, no correlation is statistically significant: the robust finding is the direction of the inversion, not its magnitude. Targeted fiscal support (EBRS/EBDS) shielded precisely the high-energy-intensity sectors that scenarios flag, making the endogenous policy response a structural blind spot of scenario-based supervision. We distinguish the 30-year bank-book horizon from our 3.5-year small-company window, and contribute a reusable, fully open validation protocol for climate scenario exercises.

## Highlights

- First backtest of a supervisory climate stress test against realised credit outcomes.
- CBES/NGFS disorderly-scenario sector ranking inverted against 2021–24 insolvencies.
- Spearman $\rho$ between −0.32 and −0.64 across variants, never positive; $n = 7$, not significant.
- Excess insolvencies (+33.4%) concentrated in low-energy-intensity services, not heavy industry.
- Targeted energy-bill support shielded exactly the sectors the scenarios flagged.
- Open, reusable validation protocol and digitised CBES sector dataset provided.

JEL codes: G21, G28, G33, Q41, Q54
Keywords: climate stress testing; scenario analysis; backtesting; corporate insolvency; energy crisis; transition risk; CBES; NGFS

Visual abstract: `visual_abstract.png`, the CBES Late Action sector ranking versus the realised excess-insolvency ranking, 2021Q3–2024Q4.

---

## 1. Introduction

Climate scenario analysis has become a core instrument of prudential supervision. The Bank of England's 2021 Climate Biennial Exploratory Scenario (CBES) asked the largest UK banks and insurers to project thirty years of credit losses under three climate policy paths [1,2], built on scenarios developed by the Network for Greening the Financial System (NGFS) [3]; parallel exercises have been run by a growing number of authorities [4], including the European Central Bank's 2022 climate risk stress test [5]. These exercises shape supervisory expectations, disclosure requirements, and, increasingly, the internal credit models of the participating institutions.

Yet no supervisory climate stress test has ever been validated against realised outcomes. This contrasts with conventional stress testing, where a small body of work confronts projections with realisations: macro stress tests failed to flag most historical banking crises [6,7]; European solvency stress tests, once macro outcomes materialised, proved informative on average [8]; the one US supervisory stress test that ran long enough to meet its own stress (OFHEO's exercise for Fannie Mae and Freddie Mac) failed [9]; and successive Federal Reserve stress-test rounds became so mutually predictable as to raise questions about their marginal information content [10]. For climate exercises, no such validation exists. The standard explanation is structural: a 30-year scenario horizon outlives any evaluation cycle, and the counterfactual (what would have happened under the scenario's policy path) never materialises. Recent reviews of climate stress testing accordingly discuss scenario design, data, and modelling at length, and validation not at all [11].

This paper argues that the first, partial test has in fact become available, and runs it. Between mid-2021 and 2024, Great Britain experienced an energy price shock of the magnitude and speed that disorderly-transition scenarios contemplate: average non-domestic gas prices, 2.333 p/kWh in 2019, first exceeded twice their 2019 average in 2022Q2 and peaked in 2023Q1 at 6.925 p/kWh (2.97 times the 2019 level), while non-domestic electricity peaked at 27.898 p/kWh in 2023Q4, 2.28 times its 2019 average [12]. The shock originated in gas markets and war rather than in carbon policy, and we are explicit below about where that analogy holds (a sudden, large, persistent repricing of fossil energy inputs for energy-using sectors) and where it breaks (energy producers gained revenue rather than losing it, and no carbon-pricing or stranded-asset channel operated). But for the energy-using economy, the crisis constitutes precisely the kind of relative-price stress that the CBES transition scenarios encode, and it arrived within months of the projections' publication. Realised credit outcomes are observable in full: the Insolvency Service publishes record-level company insolvencies for England and Wales with SIC 2007 industry codes [13].

We confront the CBES's published sectoral credit projections with these realised outcomes. The CBES results publication reports, for seven climate-vulnerable sectors, the projected change in the cumulative 30-year impairment rate on participating banks' lending under each scenario (Chart 4.4 of [1]). We digitise these values (no machine-readable annex exists; Section 4 documents the method and its $\pm 0.5$ pp precision), construct realised excess insolvencies by sector over the crisis window 2021Q3–2024Q4 relative to a 2019 baseline, and ask a deliberately modest, ordinal question: did the scenario's sector ranking point in the right direction for near-term credit stress?

The answer is no: the ranking inverted. Under the official Insolvency Service count definition, the Spearman rank correlation between the CBES Late Action (disorderly) sectoral stress ranking and realised excess insolvencies is −0.32; excluding the quarters distorted by pandemic-era insolvency restrictions it is −0.50; under a broader count definition it reaches −0.64. Across every definition and window variant we compute, the correlation ranges from −0.04 to −0.64 and is never positive. Two of the three sectors projected to be least stressed under the disorderly scenario, food manufacturing and crop and animal production, suffered the largest realised excess insolvencies (+92.6% and +61.7%); the highest-projected sector, oil and gas extraction and mining, landed roughly at the economy-wide benchmark, and the second-highest, other manufacturing, far below it (+13.9% against +34.8%). The economy-wide excess was itself large (19,694 excess insolvencies, +33.4% against a flat 2019 baseline; +12.7% to +44.8% across baseline variants), but it fell on low-energy-intensity, consumer-facing services, not on the energy-intensive industries the scenarios flag. A section-level energy-intensity gradient runs weakly negative rather than positive (Spearman $\rho = -0.19$ across 18 SIC sections), and a difference-in-differences comparison of high- against low-energy-intensity sectors finds, if anything, smaller insolvency increases in the high-intensity group (−0.093 log points, $p = 0.23$).

Three caveats discipline the interpretation, and we state them as prominently as the finding. First, with only seven published sectors, no rank correlation of any plausible magnitude is statistically significant (the minimum attainable two-sided $p$ at $\rho = 1$ is $\approx 0.0004$, but at the observed magnitudes $p$ ranges from 0.12 to 0.94); the paper's claim is the direction of the inversion, which is robust across every variant, and never its statistical significance. Second, there is a fundamental scope mismatch, which we regard not as a nuisance but as part of what a first backtest necessarily reveals: CBES projected impairments on large banks' loan books over 30 years; we observe company insolvencies dominated by small firms over 3.5 years. CBES projections were never insolvency forecasts, and this paper does not treat them as such; it tests whether the published sectoral ordering was ordinally informative about near-term credit stress in the sectors' populations of firms, which is exactly the use to which such rankings are put when supervisors, banks, and rating agencies treat "climate-vulnerable sectors" as near-term watchlists. Third, the realised outcome embeds the policy response: the Energy Bill Relief Scheme (October 2022–March 2023) and the Energy Bills Discount Scheme (April 2023–March 2024, with an Energy and Trade Intensive Industries top-up) subsidised non-domestic energy bills, with support explicitly concentrated on energy- and trade-intensive industries [14,15]; these are the sectors the scenarios flag, and this support constitutes the fiscal shield the scenarios assume away. Insolvency moratoria under the Corporate Insolvency and Governance Act 2020 additionally suppressed and then released insolvencies across the window [16].

We wish to be equally clear about what this paper is not. It is not a demonstration that the CBES was "wrong": a 30-year impairment projection cannot be falsified by 3.5 years of small-company insolvencies, and several mechanisms that reconcile the two are themselves findings of the paper. Nor is it a further contribution to the scenario-critique literature, which is already extensive. It is a constructive exercise: the first realised-outcome backtest of a supervisory climate stress test, an empirical account of why the first realised transition-like shock produced an inverted sectoral incidence, and a reusable validation protocol (open data, open code, explicit count-definition and baseline sensitivity, digitisation audit) that future exercises can be run through as realisations accumulate.

The endogenous-policy result deserves particular emphasis because it generalises. The realised outcome measures the scenario→outcome mapping inclusive of the government's reaction function. If governments reliably shield the most exposed sectors when energy prices spike, as Britain's government did, then scenario projections that exclude fiscal reaction will systematically misrank realised credit outcomes, and no refinement of the price path or the credit model will fix that. Validation of scenario-based supervision therefore has to confront policy endogeneity as a structural feature, not a sample nuisance; we return to the implications for the NGFS scenario revision and for the design of the CBES's successors in Section 7.

This paper makes three contributions. First, to the stress-testing literature, we provide to our knowledge the first backtest of any supervisory climate stress exercise against realised credit outcomes, extending the conventional-stress-test validation tradition [6–10] to the climate domain where reviews note none exists [11]. Second, to the literature on the 2021–24 energy crisis, we provide a complete sectoral anatomy of corporate insolvencies in England and Wales (19,694 excess insolvencies against a 2019 baseline) and document that it inverted the energy-intensity gradient, consistent with targeted fiscal support. Third, methodologically, we contribute the validation protocol itself, together with the first machine-readable version of the CBES sectoral projections (digitised, audited, and released), a reconciliation of record-level insolvency data to the published official statistics that is exact to the last digit, and a full accounting of how count definitions, baselines, and insolvency-procedure composition move the answer.

The remainder of the paper proceeds as follows. Section 2 positions the paper in four literatures. Section 3 describes the institutional setting: the CBES, its NGFS underpinnings, the energy crisis, and the policy interventions. Section 4 describes the data, the official-definition reconciliation, and the digitisation. Section 5 specifies the methods. Section 6 reports results. Section 7 discusses interpretation and implications for scenario-based supervision. Section 8 states limitations, and Section 9 concludes.

## 2. Literature

### 2.1 Climate stress testing

Academic climate stress testing begins with Battiston et al. [17], who propose a network-based climate stress test of European banks and establish the field's central claim: transition risk is material, unevenly distributed across sectors, and amplified by financial interconnection. Monasterolo [18] surveys the ensuing literature; Campiglio et al. [19] frame the policy question for central banks and financial regulators. On the supervisory side, De Nederlandsche Bank's energy-transition stress test [20] pioneered the translation of disruptive transition scenarios into industry-level financial stress; the ECB's economy-wide climate stress test [21] built a top-down counterpart covering millions of firms; and the ECB's 2022 supervisory exercise [5] tested banks' own capabilities. Reinders et al. [22] develop a contingent-claims approach that maps carbon-price shocks into debt and equity revaluations at the industry level. Acharya et al. [11] provide the canonical review of how supervisory climate scenarios are designed and mapped into financial outcomes. Two features of this literature motivate our exercise: sectoral rankings (which sectors are most exposed) are its most operational output, routinely translated into supervisory watchlists and bank-internal sector limits; and no validation of these outputs has, to date, been published.

### 2.2 Scenario critique

A parallel literature questions the epistemic status of long-horizon climate-economy scenarios. Pindyck's critique of integrated assessment models [23], that key inputs are arbitrary and the models "close to useless" as guides to policy magnitudes, transfers with little modification to the damage and transition modules underlying financial scenarios. Chenet et al. [24] argue that climate-related financial risk is radically uncertain, so probabilistic scenario outputs invite misplaced confidence; Fiedler et al. [25] warn that climate analytics for business risk have outrun the underlying science; and the Institute and Faculty of Actuaries' widely discussed report [26] catalogues the ways regulatory scenarios may understate risk, including benign-seeming outputs from severe narratives. The NGFS itself has responded to one strand of this critique, the mismatch between multi-decade scenario horizons and the decision horizons of financial institutions, by publishing, in May 2025, its first short-term (five-year) scenarios [27]. Our contribution to this debate is deliberately different in kind: rather than critiquing how scenarios are constructed, we test scenario output against a realisation. The distinction matters because the critique literature is extensive while the validation literature does not exist, and because our finding, that the realised ranking inverted even though the aggregate shock was large, is not one the construction-critique literature predicts.

### 2.3 Backtesting and validation of stress tests

The conventional stress-testing literature offers the template we adapt. Borio et al. [6] argue that macro stress tests are structurally ill-suited to early warning; Alfaro and Drehmann [7] show that pre-crisis stress scenarios rarely matched the severity of subsequent crises. On the validation side, Philippon et al. [8] recover banks' factor exposures from EU stress-test disclosures and show that, conditional on realised macro outcomes, projected losses predicted realised losses without systematic bias: stress tests can pass a backtest. Frame et al. [9] dissect the one that failed: OFHEO's stress test held its model and scenario static for a decade, underpredicting GSE mortgage losses just as the stress it contemplated arrived. Glasserman and Tangirala [10] show that successive Fed stress-test results became highly correlated across rounds, questioning their marginal information; Parlatore and Philippon [28] provide a theory of scenario design as optimal learning about unknown exposures. We import three lessons: validation requires confronting projections with realisations conditional on the realised shock (our energy-price conditioning); definitional choices in the outcome variable must be transparent (our dual count definitions); and a single failed backtest is informative about the mapping from scenario to outcome, not necessarily about the scenario itself (our decomposition in Section 7).

### 2.4 The 2021–2024 energy crisis and corporate distress

The macroeconomics of energy price shocks is classical [29]; the 2021–24 crisis originated in European natural-gas markets and prompted a fiscal response of unprecedented breadth. Guan et al. [30] quantify the global household cost-of-living burden; Moll et al. [31] document that feared worst-case output losses in Germany did not materialise, in large part because substitution margins exceeded engineering priors, a caution against mechanical scenario-to-outcome mappings that our results echo on the credit margin. On corporate distress under large liquidity shocks, Gourinchas et al. [32] show for the COVID episode that government support severed the usual link between shock exposure and SME failure; this is the closest analogue to our finding that energy-bill support inverted the expected insolvency gradient. For Great Britain specifically, the crisis produced a record wave of company insolvencies whose sectoral anatomy has, to our knowledge, not been systematically documented; Section 6 provides it. We are aware of no prior work connecting either literature to the validation of climate stress tests.

## 3. Institutional setting

### 3.1 The CBES and its scenarios

The Bank of England launched the CBES in June 2021 [2] and published results on 24 May 2022 [1]. Participants, the largest UK banks and insurers, projected losses over a 30-year horizon (2021–2050) under three scenarios on fixed balance sheets: Early Action (an orderly transition beginning immediately), Late Action (a disorderly transition delayed to 2031 and then compressed), and No Additional Action (no new climate policy; physical risks dominate). For banks, the exercise centred on credit risk in the lending book. The published sectoral output, the object we test, is Chart 4.4 of the results publication (p. 43): the projected change in the cumulative 30-year impairment rate (percentage points, relative to a counterfactual with no additional climate-related headwinds) for seven climate-vulnerable sectors, with the sectors' shares of participating banks' lending printed on the chart. The publication notes that projections for these transition-vulnerable sectors implied roughly a third of scenario provisions against 14% of exposures [1]; this sectoral concentration claim is central to transition-risk supervision.

Two design features matter for everything that follows. First, the CBES scenarios are built on NGFS pathways: the results publication states (p. 21) that the CBES takes the NGFS Net Zero 2050, Delayed Transition, and Current Policies scenarios as a starting point, while cautioning that the CBES scenarios "are not identical to those produced by the NGFS" [1,3]. Throughout this paper, CBES Late Action is therefore treated as the NGFS Delayed Transition (disorderly) scenario as operationalised by the Bank, and our findings speak to NGFS sectoral orderings only through that operationalisation. Second, the exercise was exploratory: the Bank did not use CBES to set capital requirements [2]. Neither feature weakens the case for validation, since sectoral rankings from exploratory exercises still steer supervisory attention and banks' internal limits, but both features constrain what a backtest can claim.

### 3.2 A realised stress arrives: the 2021–2024 energy crisis

Within months of the CBES results, the scenario's core mechanism, a sudden, large, persistent repricing of fossil energy, materialised, though it originated in war rather than carbon policy. Wholesale gas and electricity prices spiked from August–September 2021; in the DESNZ Quarterly Energy Prices data [12], average non-domestic gas prices first reached twice their 2019 average in 2022Q2 and peaked at 2.97 times that average in 2023Q1 (6.925 p/kWh against a 2019 mean of 2.333 p/kWh); electricity peaked at 2.28 times its 2019 average in 2023Q4 (27.898 p/kWh against 12.239 p/kWh). Retail non-domestic prices remained far above their pre-crisis baseline through 2024. We accordingly define the crisis window as 2021Q3–2024Q4 (14 quarters) and probe sensitivity to the window throughout.

The analogy to a disorderly transition is precise for energy users: an unanticipated, roughly threefold input-price shock concentrated exactly where energy intensity is highest, arriving faster than capital stocks can adjust. This is the defining stress of the Late Action narrative, and the NGFS itself acknowledged the resemblance in September 2022, noting that the crisis illustrated a disorderly-transition scenario but was "more adverse and more immediate than any of the NGFS scenarios" [33]. The analogy is inverted for energy producers: extraction revenues rise with prices, where a transition scenario would compress them via demand destruction and carbon pricing. Section 7 shows the results are not driven by this asymmetry alone, but any reading of the backtest must take it into account.

### 3.3 The policy environment: CIGA, EBRS, EBDS

Three interventions saturate the outcome window. First, the Corporate Insolvency and Governance Act 2020 [16] restricted statutory demands and winding-up petitions from June 2020 to March 2022, mechanically suppressing insolvencies before and during the first three quarters of our window and releasing pent-up cases thereafter; it also shifted the procedural composition of insolvencies away from compulsory liquidations towards creditors' voluntary liquidations (CVLs). Second, the Energy Bill Relief Scheme (EBRS) discounted non-domestic gas and electricity prices for all eligible businesses from 1 October 2022 to 31 March 2023 [14]. Third, its successor, the Energy Bills Discount Scheme (EBDS), ran from 1 April 2023 to 31 March 2024 with a baseline discount and a substantially higher tier for Energy and Trade Intensive Industries (ETII) [15], an explicit sectoral targeting of energy-intensive firms. The fiscal response was thus not only large but also aimed at the top of the CBES vulnerability ranking. This is the sense in which the confounder is itself a finding: any backtest of a scenario that omits fiscal reaction will measure the scenario→outcome mapping inclusive of a policy response that systematically protects the scenario's most-flagged sectors.

## 4. Data

### 4.1 Sources and provenance

Table 1 summarises the four datasets. All except the Bank of England publication are Crown or ONS material licensed under the Open Government Licence v3; download scripts, URLs, retrieval dates, and SHA-256 checksums are in the repository manifest.

Table 1: Data provenance. All data retrieved 2026-07-15 by `code/01_download.py`; checksums in `data/raw/MANIFEST.md`.

| Dataset | Source and licence | Coverage used | Role |
|---|---|---|---|
| Record-level company insolvencies | Insolvency Service, May 2026 release [13]; OGL v3 | 214,420 records (203,686 England & Wales; 10,734 Scotland), Jan 2016–May 2026, SIC 2007 to 5 digits | Outcome variable |
| CBES sectoral projections, Chart 4.4 | Bank of England CBES results, 24 May 2022 [1]; © Bank of England | 7 sectors $\times$ 3 scenarios (authors' digitisation; §4.3) | Prediction under test |
| Energy intensity by industry | ONS UK Environmental Accounts [34]; OGL v3 | 20 SIC sections, 2019 values (TJ per £ million GVA, reallocated to final consumer) | Exposure gradient |
| Non-domestic energy prices | DESNZ Quarterly Energy Prices, table 3.4.1 [12]; OGL v3 | 89 quarters, 2004Q1–2026Q1, gas and electricity p/kWh excl. CCL | Shock dating |

The analysis panel is England and Wales only (Scotland's 10,734 records are retained in the raw data but excluded to match the official E&W statistics; Northern Ireland is not covered by the record-level release). Records from the partial quarter 2026Q2 are dropped. The panel comprises 902 section–quarter cells: 41 quarters (2016Q1–2026Q1) $\times$ 22 SIC sections, containing 189,806 insolvencies under the official count definition (199,656 under the broad definition defined below). Industry is missing ("industry not captured", section V) for 2.0% of E&W records over the full panel and 1.2% within the analysis window; section V is excluded from all sectoral tables, as are sections O, T and U (public administration, households as employers, extraterritorial bodies), which are not meaningfully subject to corporate insolvency.

### 4.2 Count definitions and exact reconciliation to the official statistics

The Insolvency Service's guidance for the record-level data recommends excluding bulk cases, 'Administration to CVL' records (companies passing from administration into CVL, which would otherwise be counted twice), and Moratorium records when counting companies entering insolvency. Our official definition applies exactly this filter and is the headline throughout; the broad definition (all records) is retained as a robustness variant, because the choice is not innocuous: Administration-to-CVL cases were more numerous in the 2019 baseline year than in crisis-window years and are concentrated in larger-company sectors, so the broad definition mechanically strengthens the measured inversion (Section 6.4).

The official definition reconciles exactly with the published statistics: aggregating our record-level panel reproduces the Insolvency Service's published Table 1b total for 2023 (25,164 company insolvencies; quarterly 5,957 / 6,403 / 6,007 / 6,797) and the Table 1c count for Manufacturing in 2023 (1,993) to the last digit; an independent audit of this workspace verified the full section $\times$ year grid against the published tables with zero discrepancies. Every headline in this paper therefore rests on counts identical to those the Insolvency Service itself publishes.

### 4.3 Digitisation of the CBES sectoral projections (disclosure)

No machine-readable annex of the CBES sectoral results exists: the Bank published the sectoral projections only as a chart. The seven sector values used here were therefore digitised by the authors from Chart 4.4 (p. 43) of the results publication [1]: the page was rendered at high resolution, bar heights were measured by colour segmentation, and the pixel-to-value scale was calibrated by least squares on the axis gridlines (`code/02_clean.py`). Stated precision is $\pm 0.5$ pp; an independent re-digitisation with separate code and a different rendering scale agreed with the pipeline values to $\leq 0.2$ pp. All downstream use of these values is rank-based, and the sector ranking is identical under both digitisations in all three scenarios; the smallest adjacent gap in the Late Action ranking (2.0 pp, between forestry & fishing and crop & animal production) exceeds the precision bound by a factor of four. The values are re-plotted in this paper (Figure 2, visual abstract) rather than reproduced as a chart image, and are attributed as: "Source: Bank of England, Results of the 2021 Climate Biennial Exploratory Scenario (May 2022), Chart 4.4, © Bank of England; values digitised by the authors." Table 2 reports them in full, together with the exposure shares printed on the chart.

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

### 4.4 Energy intensity and prices

Sectoral energy intensity is the ONS Environmental Accounts measure (terajoules of energy use, reallocated to final consumer, per £ million of gross value added) at SIC section level for 2019, the last pre-shock year [34]. Shock dating uses DESNZ Quarterly Energy Prices table 3.4.1, average prices of gas and electricity purchased by non-domestic consumers excluding the Climate Change Levy [12].

## 5. Methods

### 5.1 Excess insolvencies

For sector $s$, the realised excess over the crisis window is

$$\mathrm{excess}_{s} = A_{s} - E_{s}, \qquad E_{s} = 14 \times b_{s}, \qquad (1)$$

where $A_{s}$ is the actual insolvency count over 2021Q3–2024Q4 (14 quarters) and $b_{s}$ is the sector's mean quarterly count in 2019, the last full pre-pandemic year. Percentage excess is $\mathrm{excess}_{s} / E_{s}$. The headline baseline is deliberately simple and conservative in one specific sense: 2019 is the highest pre-pandemic year, so a flat-2019 baseline yields a smaller excess than any backward average. It is not conservative against a trend counterfactual (official counts were rising steeply pre-COVID), so we report four baseline variants throughout: flat 2019 (headline), quarter-of-year-matched 2019 (seasonal), the 2017–19 average, and a linear trend fitted to 2016Q1–2019Q4 and extrapolated over the window. Aggregate results under all four appear in Section 6.1 and Table A1; the sectoral rankings that carry the backtest are less exposed to baseline choice, since a common baseline shift moves all sectors together (sector-specific pre-trends are not modelled, a limitation noted in Section 8).

### 5.2 Mapping insolvencies to CBES sectors

The seven CBES sectors are defined by SIC 2007 divisions (Table 2, column 1); record-level 5-digit SIC codes map deterministically onto them (C19; D35; B05–09; C10–12; C13–33 excluding 19; A01; A02–03), with all remaining sections forming a "rest of economy" benchmark. An independent audit re-derived sections from 2-digit divisions for all 195,574 E&W records carrying both codes and found zero inconsistencies with the mapping used here.

### 5.3 The backtest statistic

The backtest asks whether the CBES sectoral ordering was ordinally informative: we compute the Spearman rank correlation $\rho$ between the digitised scenario values (pp) and realised percentage excess insolvencies across the seven sectors, for each scenario, count definition, and window. Rank correlation is the appropriate statistic for three reasons: the units of prediction (30-year bank-book impairment points) and outcome (3.5-year insolvency excess) are incommensurable, so only ordinal agreement is testable; ranks are invariant to the $\pm 0.5$ pp digitisation error (§4.3); and sectoral rankings are how such projections are consumed in supervisory practice. With $n = 7$, statistical power is intrinsically negligible: the minimum attainable two-sided $p$-value, at $\rho = 1$, is $\approx 0.0004$, and at the magnitudes we observe $p$ ranges from 0.12 to 0.94. No correlation in this paper is statistically significant at conventional levels, and none is claimed to be. The finding we defend is the direction of the rank inversion and its robustness across every computed variant, not the statistical significance of any estimate; Pearson correlations are reported alongside for completeness.

### 5.4 The energy-intensity gradient and difference-in-differences

Because the CBES publishes only seven sectors, we complement the backtest with an economy-wide exposure gradient: the Spearman correlation between 2019 energy intensity and percentage excess insolvencies across the 18 SIC sections with meaningful insolvency counts, and the OLS regression of percentage excess on $\log_{10}(\mathrm{intensity})$,

$$\mathrm{excess}_{s} / E_{s} = \beta_{0} + \beta_{1} \log_{10}(\mathrm{intensity}_{s}) + \varepsilon_{s}, \qquad (2)$$

where $\mathrm{excess}_{s} / E_{s}$ is the percentage excess of §5.1 and $\mathrm{intensity}_{s}$ is the section's 2019 energy intensity. As a panel counterpart we estimate the difference-in-differences specification on log(1 + quarterly insolvencies) over 2019Q1–2024Q4,

$$\log(1 + Y_{st}) = \alpha_{s} + \gamma_{t} + \delta \, (\mathrm{high}_{s} \times \mathrm{post}_{t}) + \varepsilon_{st}, \qquad (3)$$

where $Y_{st}$ is the quarterly insolvency count of section $s$ in quarter $t$, $\mathrm{high}_{s}$ equals 1 for the six highest-intensity sections (A, B, C, D, E, H) and 0 for the six lowest (J, K, L, M, N, P), $\mathrm{post}_{t}$ equals 1 from 2021Q3 onwards, and $\alpha_{s}$ and $\gamma_{t}$ are section and quarter fixed effects; standard errors are clustered by section. With only 12 clusters, cluster-robust inference is fragile [35]; the estimates are reported as indicative and are in any case statistically insignificant.

### 5.5 Confounder handling

The design is explicitly descriptive: the window is saturated with policy interventions (§3.3), so no causal effect of energy prices on insolvencies is identified, and none is claimed. Confounders are handled by windowing and decomposition rather than "controlled away": (i) CIGA-era distortions are addressed by re-running the backtest on 2022Q2–2024Q4, the post-restrictions window; (ii) the CIGA-induced shift in procedural composition is probed by recomputing the backtest on CVL-only and compulsory-liquidation-only counts; (iii) count-definition sensitivity is addressed by dual-reporting official and broad definitions everywhere; (iv) the fiscal response cannot be netted out (EBRS/EBDS support was universal and its ETII targeting binds exactly on the treatment gradient) and is instead treated as a structural feature of the object under test (Section 7.2).

## 6. Results

### 6.1 The aggregate excess and its timing

Figure 1 shows the quarterly insolvency index (2019 average = 100) for the seven CBES climate-vulnerable sectors in aggregate and for the rest of the economy, above the non-domestic energy price series. Three features organise everything that follows. First, the CIGA trough: insolvencies fell by roughly half during 2020–21 while winding-up restrictions were in force. Second, the crisis-era surge: from late 2021, insolvencies climbed steeply and remained elevated through 2024. Third, throughout the crisis window the index for the rest of the economy rises above that for the climate-vulnerable aggregate: the opposite ordering to the CBES sectoral stress ranking. This is the paper's finding in summary form.

![](figures/Figure_1_timeline.png)

Figure 1: Company insolvencies in England & Wales (official Insolvency Service count definition), quarterly index (2019 average = 100), 2016Q1–2025Q4: the seven CBES climate-vulnerable sectors (Chart 4.4 aggregate) versus the rest of the economy (top panel); DESNZ average non-domestic gas and electricity prices in pence per kWh excluding CCL (bottom panel). Grey shading marks the energy-crisis analysis window 2021Q3–2024Q4. Throughout the crisis the rest of the economy rises above the climate-vulnerable aggregate, the opposite ordering to the CBES sectoral stress ranking. CIGA insolvency restrictions (June 2020–March 2022) explain the 2020–21 trough. (`figures/Figure_1_timeline.png`)

Over 2021Q3–2024Q4, England and Wales recorded 78,588 company insolvencies (official definition) against an expectation of 58,894 under the flat 2019 baseline: 19,694 excess insolvencies, +33.4%. The magnitude is baseline-sensitive in an instructive way (Table A1): a seasonal-matched 2019 baseline gives +33.8%; a 2017–19 average baseline gives +44.8% (official counts were rising steeply pre-COVID, so averaging over earlier years lowers the expectation); and a linear 2016–19 pre-trend extrapolated over the window gives +12.7%; the headline roughly halves under a trend counterfactual because part of the surge continues a pre-existing upward trend. The headline must therefore be read as "relative to a flat baseline at the highest pre-pandemic year"; under every variant, however, the excess is positive and economically large.

Its sectoral incidence is the paper's central fact. The largest percentage excesses (official definition) are in Education (+83.9%), Other services (+56.5%), Agriculture, forestry and fishing (+53.6%), Transport and storage (+50.2%), Information and communication (+48.6%), and Real estate (+42.2%); the smallest are Water and waste (−8.4%), Electricity and gas supply (+10.2%), Manufacturing (+20.1%), Administrative services (+22.5%), and Construction (+25.8%) (Table A2). The realised excess concentrated in low-energy-intensity, consumer-facing services rather than in energy-intensive industry, although under the official definition mining and quarrying (+36.3%) sits slightly above the all-section aggregate.

### 6.2 The backtest: the CBES ranking inverted

Table 3 reports realised excess insolvencies for the seven CBES sectors against the Late Action projections; Figure 2 plots them. The two most stressed sectors in the realisation, food manufacturing (+92.6%) and crop and animal production (+61.7%), are two of the three sectors the disorderly scenario ranked least stressed (14.0 pp and 10.2 pp; only forestry & fishing, at 8.2 pp, ranked lower, and it too exceeded its projection-implied rank, at +33.3%). Of the two sectors the scenario ranked most stressed, other manufacturing (38.7 pp) came in at +13.9%, far below the rest-of-economy benchmark of +34.8%, while oil and gas extraction and mining (45.4 pp) came in at +36.3%, marginally above the benchmark under the official definition (and below it, +21.9% against +32.7%, under the broad definition). Gas, steam and electricity supply, projected at 18.5 pp, recorded the smallest realised excess of all (+10.2%). The one sector where prediction and realisation broadly agree in rank, coke and petroleum manufacturing, has trivially small counts (4 insolvencies against 3.5 expected) and carries no weight.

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
| Rest of economy | n/a | 53,256 | 71,803 | +34.8% | +32.7% |

![](figures/Figure_2_backtest_scatter.png)

Figure 2: Realised excess company insolvencies (E&W, official definition, 2021Q3–2024Q4 vs 2019 baseline, %) against the CBES Late Action projected change in the cumulative 30-year bank impairment rate (pp; authors' digitisation of Chart 4.4, p. 43, © Bank of England), seven sectors. Spearman $\rho = -0.32$ ($n = 7$, $p = 0.48$; −0.54 under the broader count definition): the sectoral ranking is inverted. Two of the three lowest-projected-stress sectors, food manufacturing and crop & animal production, suffered the largest realised excess, while the highest-projected sectors landed near (oil & gas extraction/mining, +36%) or far below (other manufacturing, +14%) the rest-of-economy benchmark of +35% (dashed line). (`figures/Figure_2_backtest_scatter.png`)

Table 4 assembles the correlation evidence. The headline Spearman correlation between the Late Action ranking and realised excess (official definition, full window) is $\rho = -0.321$ ($p = 0.482$; Pearson $r = -0.438$, $p = 0.326$). Restricting to 2022Q2–2024Q4, the window free of CIGA winding-up restrictions, strengthens the inversion to $\rho = -0.500$ ($p = 0.253$). Under the broad count definition the figures are −0.536 ($p = 0.215$) and −0.643 ($p = 0.119$). Because Early Action and Late Action rank the seven sectors identically, the Early Action backtest is numerically identical. The No Additional Action scenario (the one CBES path in which transition policy never arrives, and arguably the closest narrative to the realised policy environment) is the only variant whose correlation changes sign across definitions (+0.214 official, −0.143 broad), i.e. it is uninformative in either direction. Across all Late Action variants computed, $\rho$ ranges from −0.04 to −0.64 and is never positive.

Table 4: Backtest rank correlations, CBES Late Action projections vs realised excess insolvencies ($n = 7$ CBES sectors). Spearman $\rho$ with two-sided $p$-values. No estimate is statistically significant at conventional levels; the tested claim is the robustness of the direction. Full variant grid including Early Action and No Additional Action in Table A3.

| Variant | $\rho$ | $p$ |
|---|---|---|
| Official definition, 2021Q3–2024Q4 [headline] | −0.321 | 0.482 |
| Official, 2022Q2–2024Q4 (post-CIGA) | −0.500 | 0.253 |
| Broad definition, 2021Q3–2024Q4 | −0.536 | 0.215 |
| Broad, 2022Q2–2024Q4 | −0.643 | 0.119 |
| Official, CVL-only (n = 6) | −0.200 | 0.704 |
| Official, compulsory-only, 2023Q1–2024Q4 | −0.036 | 0.939 |

### 6.3 The energy-intensity gradient: flat to inverted

If the energy crisis had stressed firms along the exposure gradient the scenarios encode, excess insolvencies should rise with energy intensity. They do not. Across 18 SIC sections, the Spearman correlation between 2019 energy intensity and percentage excess (official definition) is −0.189 ($p = 0.453$; −0.166 post-CIGA; −0.255 under the broad definition), and the OLS slope is −6.4 percentage points of excess per tenfold increase in energy intensity (Figure 3). The difference-in-differences panel estimate points the same way: the high-intensity tercile's insolvencies rose by 0.093 log points less than the low-intensity tercile's after 2021Q3 (SE 0.077, $p = 0.231$; broad definition −0.115, SE 0.075, $p = 0.123$; $n = 288$; Table A4). High-energy-intensity sectors saw, if anything, smaller insolvency increases through the largest energy price shock in the data's history.

![](figures/Figure_3_intensity_gradient.png)

Figure 3: Realised excess company insolvencies by SIC section (letters, E&W, official definition, 2021Q3–2024Q4 vs 2019, %) against ONS 2019 energy intensity (TJ per £ million GVA, reallocated to final consumer, log scale), 18 sections. Spearman $\rho = -0.19$ ($p = 0.45$); OLS slope −6.4 pp per tenfold intensity increase. Excess insolvencies in the energy crisis did not follow the energy-intensity gradient; if anything the relationship ran the other way, consistent with targeted non-domestic energy-bill support and a services-led post-moratorium rebound. (`figures/Figure_3_intensity_gradient.png`)

### 6.4 Robustness and decomposition

The direction of the inversion does not depend on the count definition; its magnitude does. The broad definition strengthens $\rho$ from −0.32 to −0.54 because Administration-to-CVL cases, concentrated in larger-company sectors including manufacturing, were more numerous in the 2019 baseline than in the window, which improves the measured relative performance of the high-projected sectors. One supporting detail flips with the definition: oil and gas extraction/mining lands marginally above the rest-of-economy benchmark under the official definition (+36.3% vs +34.8%) and below it under the broad one (+21.9% vs +32.7%). We headline the official definition because it reconciles exactly with the published statistics and is the Insolvency Service's own recommendation.

The window matters in the same direction: excluding the CIGA quarters strengthens the inversion under both definitions (−0.50 official; −0.64 broad), so the finding is not an artefact of the moratorium-era suppression.

The finding is, however, partly a story of procedural composition. Recomputing the backtest on CVL-only counts gives $\rho = -0.20$ ($n = 6$; coke & petroleum drops out because it has no 2019 CVL baseline); on compulsory-liquidation-only counts over the 2023Q1–2024Q4 recovery of that procedure, $\rho = -0.036$, essentially no correlation in either direction. The inversion is CVL-led: the post-moratorium wave of small-company voluntary liquidations in consumer-facing services is where the ranking inverts, while the compulsory margin, the procedure closest to creditor-initiated default, is merely uninformative. In neither case does the composition detail produce a positive ordering.

Across baseline variants, the aggregate excess ranges from +12.7% (linear pre-trend counterfactual) to +44.8% (2017–19 average baseline) around the +33.4% headline (Table A1). The rank correlations are insulated from common baseline shifts by construction; sector-specific pre-trends are not modelled (Section 8).

## 7. Discussion

### 7.1 What the inversion means and what it does not

The direction of the result is unambiguous across every cut of the data: the first realised transition-like shock produced a sectoral credit outcome that was, if anything, ordered against the published climate-scenario ranking. What the result means is more subtle, and we resist two over-readings at once. The over-reading from the critique side is that "the CBES got it wrong": it did not forecast insolvencies, its 30-year impairment projections remain untested on their own terms, and a war-driven gas shock under large-scale fiscal support is not the Late Action scenario. The over-reading from the defence side is that the episode is therefore uninformative: sectoral vulnerability rankings from climate exercises are consumed, in practice, as near-term supervisory watchlists (that is their operational use), and on their first encounter with a realised energy-price stress they pointed in the wrong direction. A validation exercise does not need the realisation to match the scenario exactly; it needs to establish whether the exercise's outputs were informative about the realisation that occurred, conditional on it. Conditional on the 2021–24 shock, they were not.

Four mechanisms plausibly generated the inversion, and distinguishing them matters because they carry different lessons.

The first mechanism is the endogenous fiscal response. EBRS discounted every non-domestic energy bill in the country for the peak two quarters of the shock; EBDS then targeted a higher discount tier at Energy and Trade Intensive Industries for a further year [14,15]. Support was aimed, by explicit design, at the top of the energy-intensity distribution, the same firms the CBES ranking flags. The COVID literature documents exactly this pattern: government support severs the link between shock exposure and firm failure [32]. On this reading, the scenario's ordering of exposure may even have been correct, and the realised outcome measures exposure net of a policy reaction the scenario omits.

The second mechanism is the horizon and unit mismatch. CBES projects impairments on large banks' books over 30 years; the insolvency register is dominated by small companies over 3.5 years. The exposure shares printed on Chart 4.4 make the point concrete: oil and gas extraction and mining is 1.94% of participating banks' lending. Bank exposure in the flagged sectors is skewed towards large corporates with the balance-sheet depth to absorb input-cost shocks, while the small firms that populate the insolvency register in food manufacturing and agriculture may barely appear on CBES banks' books. Ordinal disagreement between the two objects is then possible without either being wrong. But this is itself a finding with supervisory content: if the sectoral ranking of bank-book risk can invert against the sectoral ranking of firm-population credit distress during an energy shock, then bank-book scenario outputs are a poor guide to the real-economy credit surveillance they are often informally recruited for.

The third mechanism is the producer/user asymmetry. The 2021–24 shock raised fossil energy prices through scarcity, raising extraction revenues while squeezing users; a disorderly transition raises effective energy costs while compressing fossil producers' demand. For the extraction sector, the realised shock and the scenario shock point in opposite directions, and its middling realised excess (+36.3%, roughly the economy-wide benchmark) should not be scored against the scenario. The inversion, however, does not hinge on extraction: it is driven by the low-projected food-manufacturing and agriculture sectors suffering the most, and the high-projected other-manufacturing sector suffering the least; these are sectors on the energy-using side, where the analogy holds.

The fourth mechanism is procedural composition under CIGA. The post-moratorium insolvency wave was CVL-led and concentrated in consumer-facing services, and Section 6.4 shows the inversion is strongest on that margin. Part of the realised excess is a delayed clearing of pandemic-era distress landing in services sectors, not an energy-price effect at all.

We cannot cleanly apportion the inversion across these four channels with seven sectors and one episode, and we do not attempt to. The constructive point is that all four channels are generic: any future backtest of any climate stress exercise will face endogenous policy, horizon mismatch, shock-analogy asymmetries, and procedural composition. A validation protocol that makes them explicit, as ours does, is the precondition for the accumulation of episodes to become informative.

### 7.2 Endogenous policy as a structural limitation of scenario-based supervision

The fiscal-response channel deserves separate treatment because it is not a defect of this particular episode but a structural property of the object being validated. Climate transition scenarios, including the NGFS pathways, specify government policy as an exogenous driver (carbon prices, regulation) and omit the reactive fiscal function: what governments do when energy prices actually spike. The 2021–24 episode reveals that reaction function to be fast, large, and targeted precisely at the sectors transition scenarios flag as vulnerable. The realised scenario→outcome mapping therefore includes a policy shield that the scenario excludes, and if that reaction function is stable, scenario-implied sectoral credit rankings will systematically overstate relative stress in politically salient, energy-intensive sectors and understate it elsewhere. Moll et al. [31] draw a related lesson from the German gas debate, where substitution margins made worst-case engineering scenarios poor forecasts; our result adds the fiscal margin: governments also substitute, absorbing private-sector stress onto the public balance sheet. The implication for scenario-based supervision is substantial: either scenarios begin to model reactive fiscal policy (with all the political-economy modelling that entails), or their sectoral outputs must be explicitly labelled as gross-of-policy exposure orderings that may invert net of policy, and should not be used as near-term watchlists without that caveat.

### 7.3 Implications for the CBES's successors and the NGFS revision

Three design implications follow directly. First, publish backtestable outputs. The CBES sectoral projections exist only as a chart; this paper had to digitise them (§4.3). Machine-readable sectoral outputs with defined SIC mappings, at annual or five-year horizons rather than a single 30-year cumulative number, are the minimum infrastructure of validability. The NGFS's May 2025 move to short-term (five-year) scenarios [27] is the right development on the horizon dimension: five-year sectoral projections are confrontable with realised credit outcomes within a single scenario vintage's lifetime, and we would argue the short-term scenarios should ship with a stated validation plan; the protocol here is directly applicable. Second, treat ordinal informativeness as a design requirement. Supervisors consume rankings; exercises should therefore state explicitly which realised variables their rankings are supposed to order (bank impairments? firm defaults? insolvencies?), over what horizon, and gross or net of anticipated policy response. Had the CBES stated "this ranking orders 30-year bank-book impairments, gross of fiscal reaction, and is uninformative for near-term firm-population insolvency", our result would confirm rather than contradict it; but then its use as a near-term watchlist should be retired. Third, embed the fiscal reaction function. The episode provides the calibration target: a repeat exercise could include a "policy-shielded" scenario variant in which observed EBRS/EBDS-style support rules attach to the price path, letting the exercise itself reveal how much of the flagged sectoral stress survives realistic policy reaction.

### 7.4 The aggregate lesson

The aggregate stress was real and large: 19,694 excess insolvencies is a material credit event by any standard, and an exercise concerned only with system-level loss magnitudes would not be contradicted by the episode. The failure is specifically allocative, concerning which sectors were stressed, and that is the margin on which climate stress tests claim distinctive value over conventional macro scenarios. A conventional recession scenario would also have missed the episode's sectoral pattern, but it would not have claimed to predict it.

## 8. Limitations

The first limitation is the small number of sectors. The Bank published sectoral projections for only seven climate-vulnerable sectors; bank-level projections for services sectors were collected in the CBES templates but never published. All correlation-based conclusions carry $n = 7$, are statistically insignificant by construction, and are claims about direction and robustness, not magnitude.

Second, the evidence comes from one episode with an imperfect analogy to a transition. The 2021–24 crisis is one realisation, driven by war and gas scarcity rather than carbon policy; the producer/user asymmetry (§7.1) means the extraction sector's realisation cannot be scored against a transition scenario. Accumulating future episodes, and future, shorter-horizon scenario vintages [27], is the only remedy.

Third, there is a scope mismatch. The tested object is the published sectoral ranking, confronted with firm-population insolvencies; the CBES's own quantitative object, 30-year impairments on participating banks' books, remains unobservable and untested. Our claims are strictly about the ordinal informativeness of the published ranking for near-term credit stress.

Fourth, the design is descriptive. The window is saturated with interventions (CIGA, EBRS/EBDS, the wider post-pandemic recovery); no causal effect of energy prices on insolvencies is identified. The DiD estimate is indicative only, with 12 clusters [35] and statistically insignificant coefficients.

Fifth, measurement is imperfect. The CBES values are the authors' digitisation, precise to $\pm 0.5$ pp, which is immaterial for ranks (minimum adjacent gap 2.0 pp) but not exact. The headline aggregate excess is baseline-dependent (+12.7% to +44.8%); sector-specific pre-trends are not modelled, so sectors on steep pre-2019 insolvency trends (services broadly) may carry upward-biased excess relative to trend. Under the official definition the aggregate reconciles exactly with published statistics, but industry is unrecorded for 1.2% of in-window records, and coverage is England and Wales only (no Northern Ireland; Scotland excluded to match the official E&W statistics).

Sixth, insolvency is not impairment. Company insolvency is one margin of credit distress; forbearance, restructuring, equity injections, and exit by dissolution are others. A backtest on banks' realised sectoral impairment charges (data not publicly available at this granularity) could, in principle, order sectors differently.

## 9. Conclusion

The first supervisory climate stress test met its first realised stress within months of publication, and the encounter is instructive in both directions. The aggregate credit event was severe: 19,694 excess company insolvencies in England and Wales, one third above baseline. But the sectoral allocation of that stress ran against the published climate-scenario ranking in every variant we compute: the disorderly-transition ordering of seven climate-vulnerable sectors correlates negatively ($\rho$ from −0.32 to −0.64, never positive, never significant at $n = 7$) with realised excess insolvencies, the energy-intensity gradient of the excess is flat to inverted, and the sectors the scenarios rank safest, food manufacturing and agriculture, bore the heaviest realised burden while a targeted fiscal shield covered the sectors ranked most vulnerable. None of this falsifies the CBES's 30-year bank-book projections, which were never insolvency forecasts. What it does establish is that the sectoral rankings such exercises publish, and which practice informally recruits as near-term watchlists, were not ordinally informative about the first realised energy-price stress, in substantial part because realised outcomes embed a fast, large, precisely targeted fiscal reaction that the scenarios omit. The remedy is not fewer scenarios but testable ones: machine-readable sectoral outputs, shorter stated horizons, explicit declarations of what the rankings are meant to order and whether they are gross or net of policy reaction, and a standing commitment to backtesting as realisations accumulate. This paper supplies the first such backtest, its full protocol, and the data to repeat it.

---

## Data and code availability

All analysis inputs are open data: Insolvency Service record-level company insolvency statistics (May 2026 release), ONS UK Environmental Accounts energy-intensity tables, and DESNZ Quarterly Energy Prices table 3.4.1, all used under the Open Government Licence v3 [12,13,34]. The Bank of England CBES results publication is © Bank of England and is not redistributed with this paper; readers can obtain it from the Bank's website via the landing page cited in [1], and the authors' digitised values of Chart 4.4 are provided in machine-readable form (`data/processed/cbes_chart44_sectoral.csv`) with the attribution stated in §4.3. The complete pipeline (download manifests with checksums; cleaning, analysis, and figure code, `code/01_download.py` … `04_figures.py`; the processed datasets; and the visual-abstract script) reproduces every number, table, and figure in this paper from public sources. NGFS scenario data underlying the CBES are accessible via the NGFS Scenario Explorer [36] (registration required); this paper uses the NGFS Delayed Transition scenario only as operationalised by the Bank in [1].

## Acknowledgements and attribution

Contains public sector information licensed under the Open Government Licence v3.0 (Insolvency Service, DESNZ) and ONS data © Crown copyright, used under OGL v3.0. CBES sectoral values are the authors' own digitisation of Chart 4.4 of: Bank of England, *Results of the 2021 Climate Biennial Exploratory Scenario* (May 2022), © Bank of England; the chart itself is not reproduced.

---

## References

[1] Bank of England (2022). *Results of the 2021 Climate Biennial Exploratory Scenario (CBES)*. 24 May 2022. https://www.bankofengland.co.uk/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario

[2] Bank of England (2021). *Key elements of the 2021 Biennial Exploratory Scenario: Financial risks from climate change*. 8 June 2021. https://www.bankofengland.co.uk/stress-testing/2021/key-elements-2021-biennial-exploratory-scenario-financial-risks-climate-change

[3] NGFS (2021). *NGFS Climate Scenarios for Central Banks and Supervisors* (Phase II). Network for Greening the Financial System, June 2021. https://www.ngfs.net/en/publications-and-statistics/publications/ngfs-climate-scenarios-central-banks-and-supervisors

[4] Baudino, P., and Svoronos, J.-P. (2021). *Stress-testing banks for climate change – a comparison of practices*. FSI Insights on policy implementation No 34, Bank for International Settlements. https://www.bis.org/fsi/publ/insights34.htm

[5] European Central Bank (2022). *2022 Climate Risk Stress Test*. ECB Banking Supervision, July 2022. https://doi.org/10.2866/97350 (report: https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.climate_stress_test_report.20220708~2e3cc0999f.en.pdf)

[6] Borio, C., Drehmann, M., and Tsatsaronis, K. (2014). Stress-testing macro stress testing: Does it live up to expectations? *Journal of Financial Stability*, 12, 3–15. https://doi.org/10.1016/j.jfs.2013.06.001

[7] Alfaro, R., and Drehmann, M. (2009). Macro stress tests and crises: what can we learn? *BIS Quarterly Review*, December 2009. https://www.bis.org/publ/qtrpdf/r_qt0912e.htm

[8] Philippon, T., Pessarossi, P., and Camara, B. (2017). Backtesting European stress tests. NBER Working Paper 23083. https://doi.org/10.3386/w23083

[9] Frame, W. S., Gerardi, K., and Willen, P. S. (2015). *The failure of supervisory stress testing: Fannie Mae, Freddie Mac, and OFHEO*. Federal Reserve Bank of Boston Working Paper 15-4. https://www.bostonfed.org/publications/research-department-working-paper/2015/the-failure-of-supervisory-stress-testing-fannie-mae-freddie-mac-and-ofheo.aspx (SSRN: https://doi.org/10.2139/ssrn.2593492)

[10] Glasserman, P., and Tangirala, G. (2016). Are the Federal Reserve's stress test results predictable? *Journal of Alternative Investments*, 18(4), 82–97. https://doi.org/10.3905/jai.2016.18.4.082

[11] Acharya, V. V., Berner, R., Engle, R. F., Jung, H., Stroebel, J., Zeng, X., and Zhao, Y. (2023). Climate stress testing. *Annual Review of Financial Economics*, 15, 291–326. https://doi.org/10.1146/annurev-financial-110921-101555

[12] Department for Energy Security and Net Zero (2026). *Quarterly Energy Prices, table 3.4.1: Prices of fuels purchased by non-domestic consumers in the UK excluding CCL*. https://www.gov.uk/government/statistical-data-sets/gas-and-electricity-prices-in-the-non-domestic-sector

[13] Insolvency Service (2026). *Company Insolvency Statistics: May 2026* (record-level data, data tables, long-run series). https://www.gov.uk/government/statistics/company-insolvencies-may-2026

[14] Department for Business, Energy & Industrial Strategy / DESNZ (2022). *Energy Bill Relief Scheme: help for businesses and other non-domestic customers*. https://www.gov.uk/guidance/energy-bill-relief-scheme-help-for-businesses-and-other-non-domestic-customers

[15] Department for Energy Security and Net Zero (2023). *Energy Bills Discount Scheme*. https://www.gov.uk/guidance/energy-bills-discount-scheme

[16] Corporate Insolvency and Governance Act 2020 (c. 12). https://www.legislation.gov.uk/ukpga/2020/12/contents

[17] Battiston, S., Mandel, A., Monasterolo, I., Schütze, F., and Visentin, G. (2017). A climate stress-test of the financial system. *Nature Climate Change*, 7, 283–288. https://doi.org/10.1038/nclimate3255

[18] Monasterolo, I. (2020). Climate change and the financial system. *Annual Review of Resource Economics*, 12, 299–320. https://doi.org/10.1146/annurev-resource-110119-031134

[19] Campiglio, E., Dafermos, Y., Monnin, P., Ryan-Collins, J., Schotten, G., and Tanaka, M. (2018). Climate change challenges for central banks and financial regulators. *Nature Climate Change*, 8, 462–468. https://doi.org/10.1038/s41558-018-0175-0

[20] Vermeulen, R., Schets, E., Lohuis, M., Kölbl, B., Jansen, D.-J., and Heeringa, W. (2021). The heat is on: A framework for measuring financial stress under disruptive energy transition scenarios. *Ecological Economics*, 190, 107205. https://doi.org/10.1016/j.ecolecon.2021.107205

[21] Alogoskoufis, S., Dunz, N., Emambakhsh, T., Hennig, T., Kaijser, M., Kouratzoglou, C., Muñoz, M. A., Parisi, L., and Salleo, C. (2021). *ECB economy-wide climate stress test: Methodology and results*. ECB Occasional Paper 281. https://doi.org/10.2866/460490

[22] Reinders, H. J., Schoenmaker, D., and van Dijk, M. A. (2023). A finance approach to climate stress testing. *Journal of International Money and Finance*, 131, 102797. https://doi.org/10.1016/j.jimonfin.2022.102797

[23] Pindyck, R. S. (2013). Climate change policy: What do the models tell us? *Journal of Economic Literature*, 51(3), 860–872. https://doi.org/10.1257/jel.51.3.860

[24] Chenet, H., Ryan-Collins, J., and van Lerven, F. (2021). Finance, climate-change and radical uncertainty: Towards a precautionary approach to financial policy. *Ecological Economics*, 183, 106957. https://doi.org/10.1016/j.ecolecon.2021.106957

[25] Fiedler, T., Pitman, A. J., Mackenzie, K., Wood, N., Jakob, C., and Perkins-Kirkpatrick, S. E. (2021). Business risk and the emergence of climate analytics. *Nature Climate Change*, 11, 87–94. https://doi.org/10.1038/s41558-020-00984-6

[26] Trust, S., Joshi, S., Lenton, T., and Oliver, J. (2023). *The Emperor's New Climate Scenarios: Limitations and assumptions of commonly used climate-change scenarios in financial services*. Institute and Faculty of Actuaries and University of Exeter, July 2023. https://actuaries.org.uk/media/qeydewmk/the-emperor-s-new-climate-scenarios.pdf

[27] NGFS (2025). *NGFS Short-term Climate Scenarios for central banks and supervisors*. Network for Greening the Financial System, May 2025. https://www.ngfs.net/en/publications-and-statistics/publications/ngfs-short-term-climate-scenarios-central-banks-and-supervisors

[28] Parlatore, C., and Philippon, T. (2025). Designing stress scenarios. *Journal of Finance*, 80(2), 833–873. https://doi.org/10.1111/jofi.13422

[29] Kilian, L. (2008). The economic effects of energy price shocks. *Journal of Economic Literature*, 46(4), 871–909. https://doi.org/10.1257/jel.46.4.871

[30] Guan, Y., Yan, J., Shan, Y., Zhou, Y., Hang, Y., Li, R., Liu, Y., Liu, B., Nie, Q., Bruckner, B., Feng, K., and Hubacek, K. (2023). Burden of the global energy price crisis on households. *Nature Energy*, 8, 304–316. https://doi.org/10.1038/s41560-023-01209-8

[31] Moll, B., Schularick, M., and Zachmann, G. (2023). The power of substitution: The great German gas debate in retrospect. *Brookings Papers on Economic Activity*, Fall 2023, 395–481. https://doi.org/10.1353/eca.2023.a935431

[32] Gourinchas, P.-O., Kalemli-Özcan, Ş., Penciakova, V., and Sander, N. (2025). SME failures under large liquidity shocks: an application to the COVID-19 crisis. *Journal of the European Economic Association*, 23(2), 431–480. https://doi.org/10.1093/jeea/jvae041

[33] NGFS (2022). *Not too late – Confronting the growing odds of a late and disorderly transition*. Network for Greening the Financial System, September 2022. https://www.ngfs.net/sites/default/files/media/2022/09/07/not_too_late_-_confronting_the_growing_odds_of_a_late_and_disorderly_transition.pdf

[34] Office for National Statistics (2026). *Energy use: by industry reallocated to final consumer and energy intensity* (UK Environmental Accounts), release 5 June 2026. https://www.ons.gov.uk/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom

[35] Cameron, A. C., Gelbach, J. B., and Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *Review of Economics and Statistics*, 90(3), 414–427. https://doi.org/10.1162/rest.90.3.414

[36] NGFS. *NGFS Scenarios Portal*. https://www.ngfs.net/ngfs-scenarios-portal/

---

## Appendix

### Table A1: Baseline sensitivity of the aggregate excess (E&W, 2021Q3–2024Q4)

Actual insolvencies: 78,588 (official definition) / 79,547 (broad). Expected = baseline construction over the 14-quarter window. Source: `data/processed/baseline_sensitivity.csv`.

| Baseline | Expected (official) | Excess | % excess | % excess (broad) |
|---|---|---|---|---|
| Flat 2019 [headline] | 58,894 | +19,694 | +33.4% | +31.0% |
| 2019 seasonal-matched | 58,729 | +19,859 | +33.8% | +31.4% |
| 2017–19 average | 54,268 | +24,320 | +44.8% | +31.6% |
| Linear pre-trend 2016–19, extrapolated | 69,738 | +8,850 | +12.7% | +12.2% |

The near-identity of the broad-definition 2017–19 variant (+31.6%) is an artefact of bulk-processed cases inflating 2017–18 broad counts. Official counts were rising steeply pre-COVID (baseline-relevant years 2017→2019), so an average-based baseline raises the measured excess while a trend-based counterfactual roughly halves it.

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

### Table A3: Full rank-correlation grid, CBES scenario projections vs realised excess insolvencies

Spearman $\rho$ (two-sided $p$), $n = 7$ CBES sectors except where noted. Early Action ranks the seven sectors identically to Late Action, so its correlations coincide. Source: `data/processed/rank_correlations.csv`.

| Scenario | Variant | $n$ | $\rho$ | $p$ |
|---|---|---|---|---|
| Late Action | official, 2021Q3–2024Q4 [headline] | 7 | −0.321 | 0.482 |
| Late Action | official, 2022Q2–2024Q4 (post-CIGA) | 7 | −0.500 | 0.253 |
| Late Action | broad def., 2021Q3–2024Q4 | 7 | −0.536 | 0.215 |
| Late Action | broad def., 2022Q2–2024Q4 | 7 | −0.643 | 0.119 |
| Late Action | official, CVL-only, 2021Q3–2024Q4 | 6 | −0.200 | 0.704 |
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

Dependent variable: $\log(1 + \text{quarterly insolvencies})$, equation (3), 2019Q1–2024Q4; high tercile $\{\text{A, B, C, D, E, H}\}$, low tercile $\{\text{J, K, L, M, N, P}\}$; section and quarter fixed effects; post = 2021Q3 onwards; SEs clustered by section (12 clusters; inference indicative only). Source: `data/processed/did_estimates.csv`.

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
