# Research Proposals — Energy/Sustainability × Credit Risk × Data Science

**Researcher:** Kieran Zhane · **Prepared:** 15 July 2026
**Constraint set:** publicly available data only · Q1-journal rigour · PhD-by-publication coherence
**Built from:** [climate-finance × credit-risk gap analysis](../01-literature-landscape/climate-finance-credit-risk.md) · [ML-methods gap analysis](../01-literature-landscape/ml-credit-risk-methods.md) · [verified public-dataset inventory](../02-datasets/public-datasets-inventory.md) · [journal landscape](../03-journals/target-journals.md)

> **Sequencing note (15 Jul 2026):** the programme has been re-prioritised UK-first. **[UK-FIRST-PORTFOLIO.md](UK-FIRST-PORTFOLIO.md)** now carries the governing portfolio — **15 fully-specified UK-anchored papers** (UK re-scopings of #4/#8/#9/#11, seven new UK-native proposals, and the methods trio #3/#12/#17 with UK regulatory framing) — and supersedes the "Recommended starting sequence" below. This document remains the specification of record for the international papers (Phase 3 bench).

---

## How this list was built

Four independent deep-dives (two field gap-analyses, a dataset verification pass, and a journal-landscape study, all grounded in July-2026 web research) were cross-referenced. A proposal made the list only if **all four tests** pass:

1. **A named, citable gap** — either explicitly flagged in a recent review/agenda piece, or demonstrably absent from the 2023–2026 literature.
2. **Fully public data, verified this month** — every dataset below appears in the [inventory](../02-datasets/public-datasets-inventory.md) with confirmed access terms.
3. **Q1-publishable framing** — an economic mechanism or decision problem, not a classifier horse-race; matched to journals that demonstrably publish this intersection (IRFA, Energy Economics, JFS, JBF, EJOR, IJF, BSE, Ecological Economics).
4. **Portfolio coherence** — each maps to a thesis pillar: **P1** climate/energy-transition drivers of credit risk · **P2** ML methods for credit risk under regime change · **P3** distributional & policy dimensions.

**Recurring competitive advantages across the portfolio (the "moats"):**
- **Linkage effort** — papers built on dataset *joins* (GSE × FEMA, EPC × Companies House, SBA × hazards) that competitors must re-engineer.
- **Parsing friction** — free data almost nobody uses because it is clunky (SEC 17g-7 XBRL rating histories, Companies House iXBRL, EDGAR credit-agreement exhibits).
- **Methods-transfer arbitrage** — techniques mature in one field, absent in credit (conformal prediction, dynamic survival ML, probabilistic forecasting).
- **Two-community seams** — questions between literatures that don't cite each other (energy poverty × household finance; electricity-price forecasting × counterparty credit).

### Portfolio at a glance

| # | Short title | Pillar | Tier | Primary target | Lead datasets |
|---|---|---|---|---|---|
| 1 | Climate-LGD | P1 | 1 | JBF | GSE loss data × OpenFEMA × NRI |
| 2 | Chronic hazards & SME credit | P1 | 1 | J. Financial Stability | SBA FOIA × Drought Monitor/PRISM |
| 3 | Conformal prediction for credit | P2 | 1 | EJOR | Fannie/Freddie panel |
| 4 | Energy poverty → credit distress | P3 | 1 | Ecological Economics | EU-SILC panel |
| 5 | Damage-function uncertainty | P1/P2 | 1 | J. Financial Stability | NGFS × CEREP |
| 6 | Energy-crisis scenario backtest | P1 | 2 | Energy Economics | Eurostat × CEREP |
| 7 | LLM climate disclosure → defaults | P2/P1 | 2 | IRFA | EDGAR × 17g-7 ratings |
| 8 | Green redlining | P3 | 2 | Energy Economics | HMDA × LEAD; UK EPC |
| 9 | Price spikes → supplier distress | P1/P2 | 2 | Energy Economics | ENTSO-E/Elexon × Ofgem |
| 10 | Rating agencies & climate (NLP) | P1 | 2 | IRFA | 17g-7 × CEREP × GHGRP/EUTL |
| 11 | EPC × Companies House distress panel | P1/P3 | 2 | Energy Economics | UK EPC × Companies House |
| 12 | CreditShift benchmark | P2 | 2 | IJF | GSE across three crises |
| 13 | SLL/SLB contract design NLP | P1 | 3 | J. Corporate Finance | EDGAR exhibits |
| 14 | Emissions misreporting & credit | P1 | 3 | Energy Economics | Climate TRACE × GHGRP/EUTL |
| 15 | Utility pass-through PDs & policy reversal | P1 | 3 | Energy Economics | PUDL × EUTL |
| 16 | Insurance take-up & mortgage credit (RR 2.0) | P1 | 3 | J. Financial Stability | HMDA × NRI × NFIP |
| 17 | Regulator-aligned XAI test battery | P2 | 3 | EJOR | GSE/HMDA |
| 18 | Climate litigation in debt markets | P1 | 3 | J. Financial Stability | Sabin database × ratings |
| 19 | Mortgage risk under regime change (multistate competing-risks) | P2 | 1 | EJOR / IJF (route-dependent) | GSE multistate performance |

Tier 1 = start here (months 0–12) · Tier 2 = core pipeline (12–30) · Tier 3 = ambitious/opportunistic. Any 3–5 completed papers spanning ≥2 pillars form a coherent thesis (see [strategy](../00-strategy/phd-by-publication-strategy.md)).

---

## Tier 1 — Foundation papers

### 1. Climate-LGD: Loss Severity of Defaulted Mortgages in Climate-Hazard Areas

**Pillar P1 · Tier 1 · Risk: low-moderate · Flagship candidate**

**Working title:** *"Loss Given Default in a Warming World: Evidence from 25 Years of U.S. Mortgage Loss Severities"*

**The gap.** The climate-credit literature measures delinquency and default probability almost exclusively; the 2026 *Business Strategy and the Environment* systematic review and BIS WP 1274 both flag LGD as the missing parameter. Yet Fannie Mae and Freddie Mac's public loan-level files contain **realized loss-severity components** (foreclosure costs, recoveries, expenses) on credit events since 1999 — a large-sample climate-LGD study simply does not exist. LGD is under-studied because it is statistically ugly (mass points, censoring, measurement-induced mixtures), which is a moat, not a bug.

**Research questions.**
- RQ1: Are losses-given-default systematically higher for properties in high-hazard areas (FEMA NRI expected annual loss), conditional on origination characteristics?
- RQ2: Does flood-insurance coverage (NFIP take-up at ZIP/tract) buffer loss severity, and does the buffer survive the post-2021 premium repricing?
- RQ3: Do disasters shift the *composition* of loss (collateral value vs. resolution time vs. expenses), and how should IFRS 9/CECL downturn-LGD adjustments reflect hazard exposure?

**Approach.** Panel of GSE credit events 1999–2025 (3-digit ZIP) × FEMA NRI hazard scores × OpenFEMA NFIP policies (take-up) and claims × NOAA Storm Events. Two-stage LGD models (default resolution × severity), beta-mixture and quantile regressions, disaster event studies for identification; gradient-boosted severity models with hazard features for the predictive contribution. Robustness: state foreclosure-law fixed effects, judicial vs. non-judicial states, disaster-declaration timing.

**Target journals:** Journal of Banking & Finance → Journal of Financial Stability → International Review of Financial Analysis. (Methods-forward variant: EJOR.)

**Why it wins:** first-mover on an explicitly flagged parameter gap, with public data competitors assume must be proprietary.

---

### 2. Chronic Climate Hazards and Small-Business Credit Risk

**Pillar P1 · Tier 1 · Risk: low**

**Working title:** *"Slow Burn: Heat, Drought, and Small-Business Loan Defaults — Evidence from 35 Years of SBA Lending"*

**The gap.** The physical-risk literature is overwhelmingly acute-event (floods, hurricanes) and mortgage-centric; an ECB-adjacent review explicitly notes *no paper* studies drought/heat stress in SME lending, and searches confirm heat → small-business credit is white space. The reason is data habit, not data absence: the **SBA 7(a)/504 FOIA files** are loan-level, 1990–present, with observed charge-offs, borrower ZIP, NAICS industry, and lender — public, quarterly-refreshed, no registration — and almost nobody uses them for climate questions.

**Research questions.**
- RQ1: Do sustained heat and drought exposure (degree-days, U.S. Drought Monitor spells) raise small-business default hazard, and in which industries (agriculture, construction, outdoor services, energy-intensive manufacturing)?
- RQ2: How do chronic-hazard effects compare with acute disasters (FEMA declarations) in timing and persistence?
- RQ3: Does local energy-cost stress (state electricity/gas prices, EIA) amplify climate-driven default?

**Approach.** Discrete-time survival models on SBA loans (ZIP × NAICS × month) with time-varying hazard exposures from PRISM/ERA5 and Drought Monitor; continuous-treatment designs for chronic exposure; diff-in-diff around disaster declarations as the acute benchmark; competing risks (charge-off vs. prepayment). Heterogeneity by industry water/heat dependence.

**Target journals:** Journal of Financial Stability → JBF → Energy Economics.

**Why it wins:** named white space × the single most underused public credit dataset; the chronic-hazard treatment design is the methodological contribution.

---

### 3. Conformal Prediction for Credit Risk Under Regime Shift

**Pillar P2 · Tier 1 · Risk: low-moderate**

**Working title:** *"Distribution-Free Default Prediction: Conformal Guarantees for Credit Models Under Macroeconomic Regime Change"*

**The gap.** Conformal prediction is mature in ML (Angelopoulos et al. 2024; shift-robust CP 2025–26) yet **near-virgin in credit risk** — repeated targeted searches find the two literatures do not intersect. The technical obstacle is real and publishable: loan panels violate exchangeability exactly when guarantees matter most (macro shocks). Credit papers report AUC/Gini, never coverage; regulators (SR 11-7, ECB model-risk guidance) increasingly demand uncertainty statements.

**Research questions.**
- RQ1: Do standard conformal PD sets maintain coverage across the GFC, COVID, and 2022–24 rate-shock regimes in GSE data — and where do they fail?
- RQ2: Can macro-regime-weighted conformal methods restore finite-sample coverage under covariate shift, and at what efficiency cost?
- RQ3: Does group-conditional coverage provide a workable fairness guarantee (equal reliability across borrower groups in HMDA-linked designs)?

**Approach.** Freddie Mac/Fannie Mae panel 1999–2025; time-split conformal experiments across three crisis regimes; weighted/adaptive CP variants; conformalised discrete-time survival for lifetime-PD bands (IFRS 9 framing); evaluation by coverage, set size, and capital-impact translation. All code released.

**Target journals:** EJOR → International Journal of Forecasting → Decision Support Systems. (A fairness-coverage spin-off can go to a letters outlet.)

**Why it wins:** the highest impact-to-crowding ratio found anywhere in the methods review; compute-light; establishes the methods backbone reused by papers 5, 9, and 12.

---

### 4. Energy Poverty and Household Credit Distress

**Pillar P3 · Tier 1 · Risk: low**

**Working title:** *"From Cold Homes to Missed Payments: Energy Poverty and the Dynamics of Household Arrears in Europe"*

**The gap.** The energy-poverty literature (Energy Policy, Ecological Economics) and the household-finance literature (JBF, RFS) barely cite each other. Apart from one Finnish-registry CEPR paper, almost nothing models *formal credit distress* as an outcome of energy poverty — yet **EU-SILC microdata contain utility-bill arrears, mortgage/rent arrears, and ability-to-keep-home-warm in one panel across 30 countries**, spanning the 2021–23 energy crisis. Utility arrears as "shadow debt" (record levels: £3.85bn GB, ~$21bn US) is unmodelled as a leading credit indicator.

**Research questions.**
- RQ1: Does entry into energy poverty predict subsequent mortgage/rent arrears transitions, controlling for income and employment shocks?
- RQ2: Did the 2021–23 energy-price crisis shift households from energy arrears into broader credit distress, and how did national relief packages moderate this (cross-country diff-in-diff)?
- RQ3: Is the arrears hierarchy (which bills households sacrifice first) stable across welfare regimes?

**Approach.** EU-SILC longitudinal microdata (research-access application — file early); dynamic panel/multistate transition models between arrears states; energy-crisis diff-in-diff exploiting cross-country variation in price pass-through and relief design; UK deepening via Understanding Society; US comparison via SHED + the IU Utility Disconnections Dashboard.

**Target journals:** Ecological Economics → Energy Economics → Energy Policy.

**Why it wins:** bridges two non-communicating literatures with data purpose-built for the question; strong policy salience (ETS2 arrives 2027 — this paper sets up #15's household variant and a forward-simulation companion).

---

### 5. Damage-Function Uncertainty and the Credibility of Climate Stress Tests

**Pillar P1/P2 · Tier 1 (timely) · Risk: moderate · High-visibility candidate**

**Working title:** *"Fragile Foundations: Damage-Function Uncertainty and Bank Credit Losses in Climate Stress Testing"*

**The gap.** The Kotz–Levermann–Wenz (2024, *Nature*) damage function underpinning NGFS Phase V physical-risk estimates was **retracted**, and the NGFS has committed to a revised methodology by end-2026. Every scenario-based credit-loss estimate now rests on a contested empirical foundation, and practitioner critiques ("Emperor's New Climate Scenarios") argue results are simultaneously too benign and too fragile — yet **no published study quantifies how bank credit-loss estimates vary across damage-function specifications**. This is the single most citable methodological gap in climate finance right now, with a hard topicality window through 2027.

**Research questions.**
- RQ1: How sensitive are sectoral/regional PD and expected-loss projections to the choice of damage function (DICE, Burke–Hsiang–Miguel, Kahn et al., Kotz variants)?
- RQ2: Can Bayesian model averaging or robust-control bounds turn scenario outputs into decision-useful loss *ranges* rather than false-precision points?
- RQ3: What does damage-function uncertainty imply for provisioning overlays and capital planning (IFRS 9 ambiguity framing)?

**Approach.** NGFS scenario database (IIASA, public) + CMIP6/ERA5 climate fields → re-derive damage paths under competing specifications → map to sectoral PDs calibrated on ESMA CEREP default/transition statistics → propagate to loss distributions for stylised representative portfolios (EBA transparency-exercise exposures). Uncertainty decomposition: damage function vs. scenario vs. calibration.

**Target journals:** Journal of Financial Stability → Ecological Economics → Energy Economics. (Constructive framing essential — the pure-critique niche is full.)

**Why it wins:** perfectly timed against the NGFS end-2026 revision; dual climate-econometrics + credit-modelling profile required is exactly this programme's profile.

---

## Tier 2 — Core pipeline

### 6. Backtesting Transition Scenarios Against the 2022–23 European Energy Crisis

**Pillar P1 · Tier 2 · Risk: moderate**

**Working title:** *"The First Backtest: Did Climate Stress Scenarios Predict Credit Outcomes of the European Energy Crisis?"*

**The gap.** Climate stress tests are never validated — no backtesting literature exists at all. The 2022–23 energy crisis (gas +400%, electricity spikes, industrial curtailment) is effectively an out-of-sample *disorderly-transition mini-realization*: exactly the price shock NGFS disorderly scenarios contemplate. Realized outcomes are public (Eurostat sectoral insolvencies, CEREP rating transitions and default rates).

**Research questions.** RQ1: Did sectors' realized 2022–24 insolvency/downgrade experience match disorderly-scenario ordinal predictions (which sectors, how fast, how big)? RQ2: Where scenarios failed, was it the energy-price path, the pass-through assumption, or the credit-parameter mapping? RQ3: What does the exercise imply for the validity of scenario-based supervision?

**Approach.** Map NGFS disorderly-scenario sectoral stress predictions into testable orderings/magnitudes; compare against Eurostat insolvency panels and CEREP transitions 2021–2025 with synthetic-control/event-study designs (fiscal support as confounder — treat explicitly, using national support-package data). Companion decomposition of prediction error.

**Target journals:** Energy Economics → Journal of Financial Stability → Climate Policy (policy variant).

**Why it wins:** "first backtest in the literature" is a strong claim that referees can verify; complements #5 as a validation-empirics pair.

---

### 7. LLM-Extracted Climate Disclosure and Realized Credit Outcomes

**Pillar P2/P1 · Tier 2 · Risk: moderate**

**Working title:** *"Talk That Costs: Firm Climate Disclosure and Subsequent Credit Deterioration — Evidence from an Open LLM Pipeline"*

**The gap.** The text-measure ecosystem (Sautner et al. 2023 JF; ClimateBERT) links climate exposure to *market pricing* (spreads, returns) but barely to **realized credit outcomes** — rating transitions, distress, bankruptcy. Most measures also rely on proprietary transcripts. Two adjacent openings: (i) a fully open, reproducible pipeline on EDGAR 10-K risk sections scored by open-weight LLMs, validated against outcomes from the free **SEC 17g-7 rating-history files** and bankruptcy records; (ii) the ISSB/CSRD mandatory-disclosure boundary (first reports 2024–25) as a natural experiment on cheap talk vs. substance — a first-mover window closing ~2027.

**Research questions.** RQ1: Do LLM-scored transition/physical exposure and *specificity* of disclosure predict downgrades and distress 1–5 years ahead, beyond financials and sector? RQ2: Did disclosure informativeness change discontinuously at the mandatory-reporting boundary? RQ3: How robust are LLM-generated regressors to prompt/model-version variation ("econometrics of LLM measurement" — reported as a methods contribution)?

**Approach.** EDGAR full-text 10-K/20-F 2002–2026; open-weight LLM scoring with uncertainty quantification (ensembling across prompts/models; conformal calibration of labels — reuses #3 machinery); outcomes from 17g-7 XBRL histories (parse once, reuse in #10), bankruptcy dockets; survival models with text covariates.

**Target journals:** IRFA → JBF → Journal of Financial Stability; methods variant to IJF.

**Why it wins:** extends a proven top-journal recipe (measurement, not horse-race) one step it hasn't gone, with an open-data credibility advantage.

---

### 8. Green Redlining: Energy-Efficiency Criteria and Fairness in Mortgage Lending

**Pillar P3 · Tier 2 · Risk: moderate**

**Working title:** *"Green Redlining? Energy Efficiency, Lending Standards, and the Distribution of Credit"*

**The gap.** As energy-performance criteria enter underwriting (UK lenders restricting sub-EPC-E properties; EU EPBD trajectory; green mortgage products), a measurable disparate-impact channel opens: low-EPC housing correlates with low-income and minority neighbourhoods. A 2025 systematic review confirms causal fairness on real credit data is essentially unoperationalised, and **nobody has quantified green-lending disparities**. Requires fluency in both energy-performance data and fair-lending econometrics — precisely this programme's seam.

**Research questions.** RQ1 (UK): Did lender EPC-threshold policies and the MEES F/G rental ban (2018/2020) shift credit availability and pricing against low-EPC areas, and who lives there? RQ2 (US): Are "green" home-improvement and solar loans (HMDA purpose codes; PACE programme data) allocated equitably conditional on creditworthiness proxies, and do energy-cost burdens (DOE LEAD) compound denial disparities? RQ3: What fairness criterion is appropriate when the underwriting variable (energy efficiency) is both risk-relevant and socially correlated — and what does causal mediation attribute to it?

**Approach.** UK: EPC open register × lender criteria (hand-collected product terms) × sub-regional lending/possession statistics; MEES as natural experiment. US: HMDA (race/ethnicity/sex, pricing, denials, tract) × DOE LEAD × NRI overlays; causal mediation decomposition (extending the 2026 HMDA mediation template to green products).

**Target journals:** Energy Economics → JBF → Ecological Economics (framing-dependent); short sharp first result to Finance Research Letters.

**Why it wins:** an emergent policy collision (decarbonisation mandates vs. fair lending) with no incumbent literature; both regulators (CFPB, FCA) on record caring.

---

### 9. Electricity Price Spikes and Energy-Supplier Distress: An Early-Warning Model

**Pillar P1/P2 · Tier 2 · Risk: moderate**

**Working title:** *"When the Spark Spread Kills: Predicting Energy-Supplier Failure from Public Market Data"*

**The gap.** The 2021 Texas Uri collapse and the ~30 UK retail-supplier failures of 2021–22 exist in the literature only as case studies; **no predictive early-warning literature links public market data to supplier/utility distress**. The gap persists because electricity-price forecasters and credit economists don't co-author. Public data covers both sides: ERCOT/ENTSO-E/Elexon prices and system data; Ofgem supplier registers and failure dates; utility financials via Companies House/EDGAR.

**Research questions.** RQ1: Do spike frequency/severity, implied hedge-position proxies (spark spreads, load-weighted purchase costs vs. capped retail revenue), and customer-book composition predict supplier failure hazard? RQ2: How far ahead is failure predictable, and would simple public-data indicators have flagged the 2021–22 UK cohort? RQ3: What do calibrated failure probabilities imply for mutualised-cost regimes (supplier-of-last-resort levies) and prudential retail-market regulation?

**Approach.** Survival analysis on the census of GB licensed suppliers (Ofgem register) 2015–2025 — small-N events handled by hazard modelling, not rare-event classification; features from Elexon settlement data and price-cap vs. wholesale-cost squeeze; Texas/ERCOT replication. Probabilistic price scenarios (conformal EPF — reuses #3) propagated into distress probabilities.

**Target journals:** Energy Economics → International Journal of Forecasting → IRFA. (PPA counterparty-CVA extension is a separate Quantitative Finance-track paper if desired.)

**Why it wins:** two-community seam + a complete public natural experiment; regulator-actionable.

---

### 10. Do Rating Agencies Act on Climate? Evidence from the Full Public Record of Rating Actions

**Pillar P1 · Tier 2 · Risk: moderate**

**Working title:** *"Words and Notches: Climate Language and Rating Actions in the Complete NRSRO Record"*

**The gap.** Studies simulate what ratings *should* do under warming (Klusak et al. 2023) or regress rating levels on emissions; almost none exploit the public record of rating **actions** — the **SEC Rule 17g-7 XBRL files publish every action by all 10 NRSROs since 2012** (the XBRL friction is why they're unused), alongside ESMA CEREP/ERP for Europe and scrapeable rationale press releases. Separately, Aswani et al.'s (RoF 2024) vendor-estimated-emissions critique has not been run on the *credit* side: do results differ using disclosed (GHGRP/EUTL) vs. estimated emissions?

**Research questions.** RQ1: Does climate/transition language in rating rationales predict or merely accompany downgrades, and has its incidence and severity-gradient changed post-Paris/post-2022? RQ2: Are carbon-intensive firms' actions systematically more severe conditional on financials — and does the answer flip between disclosed and vendor-estimated emissions? RQ3: Do agencies diverge on climate (an agency-fixed-effect "climate rater effect" in the divergence spirit of Berg et al.)?

**Approach.** Parse the 17g-7 XBRL corpus (build once — shared infrastructure with #7); NLP on press-release rationales; link to GHGRP/EUTL emissions via GLEIF; event studies around climate policy shocks (CBAM, IRA and its rollback); CEREP transition matrices as the EU cross-check.

**Target journals:** IRFA → JBF → Journal of Financial Stability.

**Why it wins:** a little-known free dataset whose parsing cost is the moat; answers a question regulators (ESMA CRA supervision) actively pose.

---

### 11. Building Energy Efficiency and Firm Financial Distress: The EPC × Companies House Panel

**Pillar P1/P3 · Tier 2 · Risk: moderate-high (matching effort)**

**Working title:** *"Efficient Premises, Resilient Firms? Energy Performance and SME Distress in the Universe of UK Companies"*

**The gap.** No one has publicly built the panel joining the **UK non-domestic EPC register** (address-level energy performance) to **Companies House iXBRL accounts and insolvency events** — both open, both UK-complete, including *private SMEs* invisible to Compustat/Orbis studies. The 2022–23 energy-price shock provides treatment variation: energy-inefficient premises should transmit price shocks to margins and distress. Guin–Korhonen (BoE) showed the household-mortgage analogue; the *firm* side is untouched.

**Research questions.** RQ1: Conditional on sector, size, and age, do firms operating from low-rated premises exhibit higher distress hazard (insolvency filings, strike-offs, late filing, going-concern flags)? RQ2: Did the 2022 energy shock widen the efficiency-distress gradient (diff-in-diff by energy intensity × EPC band)? RQ3: Is premises efficiency priced into trade-credit behaviour (payment-practices reporting data)?

**Approach.** Address/postcode matching of non-domestic EPCs to registered offices/trading addresses (matching quality analysis is itself a documented contribution); iXBRL parsing for financials; survival models with the 2022 shock interaction; UK payment-practices disclosures as a novel outcome.

**Target journals:** Energy Economics → Business Strategy and the Environment → IRFA.

**Why it wins:** a linkage moat on two fully open registers; produces reusable data infrastructure for UK-track papers (with #8's UK arm).

---

### 12. CreditShift: A Public Benchmark for Credit Models Under Regime Change

**Pillar P2 · Tier 2 · Risk: low-moderate · High-citation candidate**

**Working title:** *"CreditShift: Benchmarking Default-Prediction Robustness Across Three Crises"*

**The gap.** Vision has WILDS; tabular ML has TableShift; **credit has no temporal/regime OOD benchmark** despite the GSE files spanning three distinct crises (GFC, COVID + forbearance, 2022–24 rate shock). Every "robust credit ML" paper invents its own splits, making results incomparable. Benchmark papers are undervalued by convention and overvalued by citation counts.

**Research questions.** RQ1: How much do state-of-the-art credit models degrade — in discrimination, calibration, *and* coverage — across regime boundaries under standardized splits? RQ2: Which adaptation strategies (reweighting, domain-robust objectives, recalibration, conformal wrappers) actually help, and when? RQ3: What monitoring statistics best anticipate degradation (lead-lag analysis against the delayed-label reality)?

**Approach.** Curate fixed regime-based train/test splits from Fannie/Freddie (documented, versioned, redistributable as code + build scripts respecting licence terms); baseline zoo; standardized metric suite (AUC decay, ECE decay, coverage decay, fairness-metric drift); public leaderboard. Position within model-risk regulation (SR 11-7, ECB TRIM) for the finance audience.

**Target journals:** International Journal of Forecasting → EJOR → (dataset track: NeurIPS D&B as a visibility complement — not a thesis paper but a citation engine).

**Why it wins:** infrastructure the whole field then cites; makes every subsequent methods paper (#3, #17) cheaper and more credible.

---

## Tier 3 — Ambitious / opportunistic

### 13. The Anatomy of Sustainability-Linked Debt: Contract Design from EDGAR Exhibits

**Pillar P1 · Tier 3 · Risk: moderate-high · Highest-prestige upside**

**Working title:** *"Ratchets, Loopholes, and Cheap Promises: The Contract Design of Sustainability-Linked Debt"*

**The gap.** SLB/SLL research works from vendor flags (DealScan says "sustainability-linked" but not what the KPI is). **US credit agreements are filed as EDGAR exhibits** — NLP extraction of KPI types, margin ratchets, step-up/down sizes, verification and call clauses is fully public-data feasible and academically unexploited. Nobody has assembled the *realized* record either: what fraction of SLBs missed targets, or were called just before observation dates (the World Bank-documented loophole)?

**Research questions.** RQ1: What does the population of SLL/SLB contracts actually contain (KPI materiality, penalty asymmetry, verification strength) — a design taxonomy? RQ2: Are weaker designs priced (spread/greenium differences), or is design ignored (the Energy Economics 2026 non-reward result at contract-level resolution)? RQ3: How often do step-ups trigger, and does call-before-test opportunism concentrate in weakly designed contracts?

**Approach.** EDGAR full-text exhibit retrieval; LLM-assisted clause extraction with human-validated schemas (measurement-uncertainty reporting per #7's methods); match to issuance pricing and post-issuance sustainability reports; loophole event analysis around observation dates.

**Target journals:** Journal of Corporate Finance → JBF → Management Science (contract-design framing) — the portfolio's ABS-4 shot beyond EJOR.

**Why it wins:** contract-level data no one else has assembled; theory papers (Barbalau–Zeni) are waiting for exactly this evidence.

---

### 14. Emissions Misreporting and the Price of Credit

**Pillar P1 · Tier 3 · Risk: moderate-high**

**Working title:** *"Seen from Space: Satellite-Estimated Emissions, Disclosure Gaps, and Credit Risk"*

**The gap.** Aswani et al. (RoF 2024) showed vendor-estimated emissions drive equity results; the credit literature has not absorbed the critique. **Climate TRACE** (independent, asset-level, satellite-informed) can be compared against self-reported GHGRP/EUTL emissions to construct a firm-level **disclosure-divergence measure** — a proxy for misreporting/greenwashing risk — whose credit-market pricing (rating actions, spreads) is untested.

**Research questions.** RQ1: How large and persistent are firm-level gaps between independent estimates and regulatory self-reports, and where do they concentrate? RQ2: Is divergence priced in credit markets or ratings, unconditionally and after greenwashing-enforcement salience shocks? RQ3: Does divergence predict subsequent restatements, enforcement, or litigation (bridge to #18)?

**Approach.** Asset→firm aggregation via Climate TRACE ownership + GLEIF; measurement-error modelling to separate genuine divergence from estimation noise (the hard, publishable part); outcomes from 17g-7/CEREP and TRACE-academic bond spreads (budget $500/yr — flag as the one near-public exception, with a fully-public ratings-only variant).

**Target journals:** Energy Economics → IRFA → JBF.

**Why it wins:** new measurement + a live integrity debate; validation infrastructure shared with #10.

---

### 15. Utility Credit Risk Under Two-Sided Transition Policy

**Pillar P1 · Tier 3 · Risk: moderate**

**Working title:** *"Pass-Through or Fall Through: Carbon Costs, Policy Reversal, and the Credit Quality of Electric Utilities"*

**The gap.** The IO literature measures carbon-cost pass-through; the credit literature assumes it. No paper builds **pass-through-adjusted transition PDs** — and regulated utilities are the tractable case because tariffs, fuel mixes, emissions, and regulated financials are all public (**PUDL** pre-links FERC Form 1 × EIA-860/861/923 × EPA CEMS; EUTL covers the EU side). Meanwhile nearly all transition-risk modelling assumes monotone tightening; the 2025 IRA rollback is a live *reverse-transition* natural experiment on renewables-heavy vs. fossil-heavy utility credit.

**Research questions.** RQ1: How heterogeneous is carbon-cost pass-through across regulatory regimes, and how much does it attenuate carbon-price PD impacts? RQ2: Did support-withdrawal shocks reprice utility credit (ratings, spreads) asymmetrically to tightening shocks? RQ3: What do two-sided policy scenarios imply for utility sector stress testing?

**Approach.** PUDL panel of US utilities (financials × generation mix × emissions); rate-case pass-through estimation; structural-plus-reduced-form PD modelling under carbon-price paths; event studies around 2025–26 federal policy reversals using 17g-7 actions and public bond indices; EU comparison via EUTL free-allocation shortfalls.

**Target journals:** Energy Economics → Energy Policy → JBF.

**Why it wins:** the sector where every needed variable is public; policy-reversal angle has no incumbent.

---

### 16. Insurance Take-Up, Premium Shocks, and Mortgage Credit Supply

**Pillar P1 · Tier 3 · Risk: moderate-high (crowding risk)**

**Working title:** *"Uninsured and Unpriced: Flood-Insurance Take-Up and the Allocation of Mortgage Credit"*

**The gap.** Post-Ouazad–Kahn work on climate and mortgage markets omits the **insurance take-up margin** — OpenFEMA's NFIP *policies* file reveals coverage density at tract/ZIP, letting one condition hazard effects on whether risk is actually insured. NFIP Risk Rating 2.0 (2021–23 phase-in) is a large, plausibly exogenous premium re-pricing that remains underexploited for *credit* outcomes. (The premium→delinquency channel per se is owned by Ge et al./Keys–Mulder — differentiation is the supply side: approval, pricing, securitization routing.)

**Research questions.** RQ1: Do lenders price or ration risk differently where hazard is high but insurance take-up is low? RQ2: Did RR 2.0 premium shocks shift originations, spreads, and GSE-securitization routing across risk gradients? RQ3: Does take-up mediate post-disaster credit contraction?

**Approach.** HMDA (tract) × FEMA NRI × NFIP policies/claims; RR 2.0 premium-change exposure as the shock; lender-level heterogeneity via HMDA reporter identity; securitization channel via GSE loan-level acquisition files.

**Target journals:** Journal of Financial Stability → JBF → JEEM (long-shot with strong identification).

**Why it wins:** the named omitted margin in a hot literature — but execute fast; this area crowds quickest of the eighteen.

---

### 17. A Regulator-Aligned Evaluation Battery for Explainable Credit Models

**Pillar P2 · Tier 3 · Risk: moderate**

**Working title:** *"Explainability the Supervisor Can Use: Operationalising Regulatory Expectations for ML Credit Models"*

**The gap.** SHAP-application papers are dead, but **explanation *evaluation* is open**: almost no work tests explanations against the criteria supervisors actually articulate (EBA ML-IRB follow-up 2023; ECB Guide to Internal Models 2025 revision) — stability, disagreement across methods, plausibility against economic priors, recourse robustness under retraining. The XAI "disagreement problem" is documented generically but not for adverse-action reasons in credit.

**Research questions.** RQ1: How often do standard XAI methods disagree on the top adverse-action reasons for the same rejected applicant, and what drives it? RQ2: Which model classes pass a supervisory-aligned battery (stability under resampling/retraining, monotonicity consistency, recourse validity over time) at what accuracy cost? RQ3: Can the battery be standardized as an open audit protocol?

**Approach.** Codify EBA/ECB criteria into quantitative tests; apply to model zoo (scorecards → GBMs → neural) on GSE/HMDA/FICO-HELOC data; retraining/temporal-shift experiments reusing #12 splits; release the audit suite.

**Target journals:** EJOR → Decision Support Systems → IJF.

**Why it wins:** converts a regulatory text into a research instrument; strong practitioner citation flow.

---

### 18. Climate Litigation Risk in Debt Markets

**Pillar P1 · Tier 3 · Risk: moderate-high (race risk)**

**Working title:** *"Sued and Downgraded: Climate Litigation and the Cost of Corporate Debt"*

**The gap.** Exactly one systematic paper exists (ECB WP 3087 — bank loan spreads). Bonds, rating actions, CDS-proxies, and sovereign litigation are open, and the **Sabin Center litigation database is public** and hand-matchable to issuers. The field standardizes within ~2 years — early-mover territory with an expiry date.

**Research questions.** RQ1: Do filings and adverse decisions move bond spreads and rating actions, and does severity vary by case type (damages vs. disclosure vs. permitting)? RQ2: Are spillovers priced (same-sector non-defendants)? RQ3: Does litigation exposure interact with disclosure quality (#7) and misreporting (#14)?

**Approach.** Sabin database event-matching to issuers via GLEIF; event studies on TRACE-academic bond data and 17g-7 rating actions; heterogeneity by jurisdiction and case posture; sovereign arm via Urgenda-style cases × sovereign spreads (public).

**Target journals:** Journal of Financial Stability → JBF → JEEM.

**Why it wins:** shares every piece of infrastructure with #7/#10/#14, so marginal cost is low; clear novelty while the window lasts.

---

### 19. Mortgage Risk Under Regime Change: Multistate Competing-Risks Learning (UK-M4)

**Pillar P2 · Tier 1 · Risk: moderate · Added 2026-07-19 (user proposal) · reuses the GSE infrastructure built for the methods trio**

**Working title:** *"Mortgage Risk Under Regime Change: Dynamic Competing-Risk Learning, Spatial Dependence, and Out-of-Time Calibration"*

**Contributions (as proposed).**
1. A leakage-free multistate mortgage-performance dataset.
2. Joint prediction of prepayment, delinquency, cure, modification and foreclosure.
3. A spatial-temporal survival model compared with econometric and deep-learning benchmarks.
4. Evaluation across the financial crisis, COVID-19 and the rate-hiking regime.
5. Portfolio-level loss and calibration analysis.
6. Reproducible code, model cards and sensitivity tests.

**Publication routing (as proposed).** A considerably stronger publication story than pure default classification. The best route depends on discipline: a finance journal will expect economic mechanisms and valuation implications; an information-systems / data-science journal will weight methodological novelty, explainability, robustness and reproducibility more heavily. Q1 cannot be guaranteed, but the scale, methodological depth and economic relevance are competitive.

**Programme fit / feasibility (added).** Very high infrastructure reuse: the Freddie SFLLD ingestion adapter (`_shared-credit-data/code/gse_freddie.py`), the regime taxonomy (pre-GFC / GFC / COVID / rate-shock), and UK-M1's conformal calibration transfer directly. It generalises UK-M1 from a single ever-default outcome to the full multistate transition structure the performance file already carries: prepayment (zero-balance code 01), the delinquency ladder (current loan delinquency status), cure (return to current), modification (modification flag), and foreclosure / REO (zero-balance codes 03/09). "Leakage-free" and "out-of-time calibration" are exactly this programme's discipline (no shuffled CV across a regime boundary; the survival apparatus already enforces `regime_ordered_split`). Honest constraints to design around: SFLLD geography is state / MSA / 3-digit ZIP, so "spatial dependence" is at MSA/ZIP3 resolution (Moran's I on MSA is feasible; parcel-level is not); the COVID (2020–2021) vintages are pending download; and a full-population competing-risks fit needs the person-period expansion vectorised (currently row-wise). Sequencing: a natural UK-M4 once M1–M3 land, since it reuses their pipeline end-to-end. Target: EJOR / Decision Support Systems if methods-led, or Journal of Financial Stability / IJF if mechanism-and-valuation-led.

---

## Deliberately excluded (saturated or infeasible) — do not resurrect

- Classifier horse-races on LendingClub/German Credit/Kaggle sets (LendingClub frozen ~2020; referee hostility confirmed).
- Carbon-intensity × spread cross-sections; Paris-Agreement event studies; another greenium estimate (80-study meta-analysis exists).
- China A-share ESG-cost-of-debt panels; generic ESG+ML distress prediction.
- SHAP-plots-as-contribution; drift-detector and fairness-mitigator comparisons on toy data; new tabular GANs.
- Designs requiring DealScan, AnaCredit, Orbis, Moody's URD, credit-bureau microdata, or bulk ESG ratings (verified non-public).
- Anything whose lead dataset is a ToS-grey scrape (Yahoo ESG bulk, transcript scraping) — journals increasingly probe licences.

## Recommended starting sequence

1. **Now → month 9:** Paper 3 (conformal credit — fastest to results, builds shared infrastructure) + begin data engineering for Papers 1–2 (GSE/FEMA and SBA/hazard joins). Spin the first crisp finding into a Finance Research Letters short paper for an early Q1 win.
2. **Months 6–18:** Papers 1, 2 and 4 in parallel (three different data pipelines, one per pillar — thesis coverage secured early). Submit Paper 5 while the NGFS-revision window is hot.
3. **Months 18–30:** Two or three of Papers 6–12 chosen by which Tier-1 papers hit, reusing infrastructure (17g-7 parser feeds 7/10/14/18; EPC pipeline feeds 8/11; CreditShift splits feed 12/17).
4. **Throughout:** preprint everything (SSRN + arXiv q-fin); archive US federal datasets on download (GHGRP rescission proposed, NOAA products retiring); re-verify journal metrics each June.

**Enrolment note:** target universities with clear PhD-by-publication policies (verified examples: Wolverhampton 3–10 works; Swansea 3–10; Portsmouth 5–10k-word commentary; Essex equivalence standard — details in the [journals analysis](../03-journals/target-journals.md)).
