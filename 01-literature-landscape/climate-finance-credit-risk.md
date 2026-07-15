# Climate/Energy/Sustainability Finance × Credit Risk: Literature Landscape & Open Gaps (2023–2026)

**Prepared for:** Kieran Zhane — PhD-by-publication planning
**Date:** July 2026
**Constraint set:** Papers must be feasible with publicly available data only, and rigorous enough for Q1 journals (Energy Economics, Journal of Banking & Finance, Journal of Financial Stability, Ecological Economics, Journal of Corporate Finance, Journal of Environmental Economics & Management).
**Method:** Grounded in live web research (July 2026) across SSRN, arXiv q-fin, NBER, ECB/BIS/BoE/Fed/NGFS working paper series, ScienceDirect/Wiley/Springer journal listings, and recent systematic reviews. Journal attributions are as found; a few very recent items are still at working-paper stage (flagged).

---

## Executive framing

Three meta-observations run through everything below:

1. **The field has moved from "is climate risk priced?" to "how, when, and through which credit-risk parameter?"** The first-generation question (does carbon intensity correlate with spreads/ratings?) is saturated. The open frontier is in *parameters other than PD* (LGD/EAD are nearly untouched), *hazards other than floods/hurricanes* (heat, drought, subsidence), *borrower classes other than large listed firms* (SMEs, households, private firms, EM sovereigns), and *dynamics other than monotone policy tightening* (policy reversal, scenario uncertainty, insurance-market feedback).
2. **A credibility crisis in scenario/damage-function methodology opened in 2025.** The Kotz–Levermann–Wenz (2024, *Nature*) damage function underpinning NGFS Phase V physical-risk estimates was retracted, and the NGFS has committed to a revised methodology for end-2026. Practitioner critiques ("The Emperor's New Climate Scenarios", Bank Policy Institute posts, Green Central Banking) argue scenarios are simultaneously too benign (missing tipping points, compound shocks) and too fragile (overfit damage functions). This is a live, citable, high-visibility methodological gap.
3. **A 2026 systematic review (Raimondi et al., *Business Strategy and the Environment*) documents that innovation in climate-adjusted credit-risk estimation is happening in grey literature (consultancies, regulators) and "lacks empirical validation in academic research."** That is an explicit invitation: academically rigorous, replicable versions of what banks/vendors are doing informally is a publishable programme in itself.

---

## 1. Climate transition risk → corporate & sovereign credit risk

### (a) Influential / recent papers

| Paper | Venue / year | One-line finding |
|---|---|---|
| Seltzer, Starks & Zhu, "Climate Regulatory Risk and Corporate Bonds" | NBER WP 29994 / NY Fed SR 1014 (2022, widely cited) | High emitters get lower ratings and higher yield spreads, concentrated in strict-regulation states; structural model attributes this to higher asset *volatility*, not lower asset values. |
| Bolton & Kacperczyk | JFE 2021; JF 2023 (global) | The "carbon premium" in equities — anchor for the whole pricing debate; contested (see Aswani et al.). |
| Aswani, Raghunandan & Rajgopal | Review of Finance 2024 | Carbon-premium results are driven by *vendor-estimated* (not disclosed) emissions and unscaled emissions — a data-quality critique that infects credit-side studies too. |
| Ugolini, Reboredo & Ojea-Ferreiro, "Is climate transition risk priced into corporate credit risk? Evidence from CDS" | Research in International Business and Finance (2024); also Bank of Canada SWP 2023-38 | A transition-risk factor shifts the CDS term structure of vulnerable firms only. |
| Blasberg, Kiesel & Taschini, "Carbon Default Swap" | J. Financial Stability (2023/24; earlier LSE Grantham WP) | CDS-implied carbon risk exposure measure; transition risk shows up in the cross-section of CDS. |
| Kölbel, Leippold, Rillaerts & Wang, "Ask BERT" | J. Financial Econometrics 2024 | NLP-measured *disclosed* transition risk raises short-end CDS spreads; physical-risk disclosure matters less. |
| Capasso, Gianfrate & Spinelli | J. Cleaner Production 2020 | Higher carbon intensity → lower Merton distance-to-default. |
| Carbone, Giuzio, Kapadia et al. | ECB WP 2631 (2021) | Firms with commitments/targets have better ratings; emissions levels penalized post-Paris. |
| Le Guenedal, "Corporate debt value under transition scenario uncertainty" | Mathematical Finance 2025 | Structural model where the carbon-tax path is *learned*; scenario uncertainty itself raises default risk beyond the known-scenario case. |
| IMF WP "Default Risk and Transition Dynamics with Carbon Shocks" | IMF 2023 | Mean PD shocks under Delayed-Net-Zero 2030: Utilities +19.7%, Materials +11.8%, Energy +9.8%. |
| Klusak, Agarwala, Burke, Kraemer & Mohaddes | Management Science 2023 | Simulated climate-adjusted sovereign ratings: warming implies multi-notch downgrades, concentrated post-2030. |
| BIS WP 1275, "Decoding climate-related risks in sovereign bond pricing" (also ECB WP 3135) | 2025 | Global evidence on how physical vs transition risks enter sovereign spreads; effects concentrated in EMs. |
| ECB, "From words to deeds: incorporating climate risks into sovereign credit ratings" | ECB Research Bulletin / WP 2025 | Physical-risk effects on sovereign ratings are small; emission-reduction ambition rewarded only post-Paris. Andersen (2025, *Kyklos*) finds no systematic climate responsiveness in ratings. |

### (b) What is genuinely unresolved, and why

- **LGD and recovery rates under transition risk — near-empty.** The 2026 BSE systematic review and Risk.net practitioner pieces both flag that PD dominates and LGD/EAD are barely modelled. Why: recovery data are proprietary (Moody's URD, Global Credit Data), defaults are rare, and climate-differentiated recoveries need long horizons. Even conceptually, whether a defaulted coal firm's collateral recovers less than a defaulted retailer's is unmeasured.
- **Emissions data quality as an econometric problem in credit studies.** Aswani et al. showed vendor-estimated emissions drive equity results; nobody has systematically replicated the *credit* literature (spreads, ratings, CDS) contrasting disclosed (EPA GHGRP, EU ETS EUTL — both public) vs vendor-estimated emissions. Gap exists because most credit papers licensed one commercial dataset and never cross-validated.
- **Scope 3 / value-chain propagation of carbon cost into credit risk.** Theory is emerging (mean-field game of defaults, arXiv 2025; "transition matrices with value-chain effect"), but empirical evidence is thin because supply-chain linkages + emissions + credit outcomes rarely coexist in one dataset.
- **Two-sided (reversal) policy risk.** Nearly the entire literature assumes monotone tightening. The 2025 US rollback of IRA clean-energy support is a live natural experiment in *reverse transition risk* — repricing of renewables developers' credit vs fossil credit. Unstudied because it only just happened.
- **Sovereign transition risk in EMs (fossil-rent dependence).** Physical-risk sovereign pricing is now well covered (BIS 1275; Cevik & Jalles; Beirne et al.); *transition* exposure of hydrocarbon-dependent sovereigns (fiscal revenue at risk under demand destruction) has far less careful empirical work, mostly grey literature. Data exist and are public (WDI fossil rents, EMBI-proxy yields via FRED/ECB, ratings histories).
- **Do rating agencies actually move on climate events?** Studies simulate what ratings *should* do (Klusak et al.) or regress ratings on emissions; few use the public record of rating *actions and rationales* (ESMA CEREP statistics + scrapeable press releases) to test whether climate language predicts/accompanies actions. NLP-on-rating-actions is feasible and mostly unexploited.

### (c) Tractable with public data

- Rating-action NLP study: ESMA CEREP (public), agency press releases, Sabin/EPA/EUTL covariates. Q1 fit: JBF, J. Financial Stability.
- Disclosed-vs-estimated emissions replication for credit outcomes: EPA GHGRP + EUTL + FINRA-disseminated TRACE bond data (academic access; some aggregates free) + ESMA ratings. Fit: Energy Economics, RoF-adjacent.
- EM sovereign transition exposure: all-public macro data. Fit: Energy Economics, JIMF, Ecological Economics.
- Policy-reversal event studies (IRA rollback, EPA rule changes): ratings actions, public bond indices, muni/utility issuers. Timely.

### (d) Crowded — avoid

- Yet another "carbon intensity × bond/CDS spread" cross-sectional panel on US/EU listed firms. Saturated since ~2022; referees now demand identification plus data-quality robustness.
- Paris Agreement event studies. Done to death.
- Simple ESG/emissions → rating-level regressions on Bloomberg/Refinitiv samples.

---

## 2. Physical climate risk → mortgage / retail / SME credit risk

### (a) Influential / recent papers

| Paper | Venue / year | One-line finding |
|---|---|---|
| Ouazad & Kahn | RFS 2022 | Post-disaster, lenders originate-to-securitize at conforming-loan bunching points — climate risk is shifted to GSEs/taxpayers. |
| Issler, Stanton, Vergara-Alert & Wallace | WP (Berkeley, updated) | California wildfires raise delinquency and forbearance inside fire perimeters; damage is the driver. |
| Bakkensen & Barrage | RFS 2022 | Heterogeneous SLR beliefs distort coastal housing prices — the belief channel behind collateral risk. |
| Kousky, Palim & Pan | J. Housing Research 2020 | After Harvey, uninsured flooded borrowers were ~2x more likely to become delinquent — insurance is the buffer. |
| Ge, Johnson & Tzur-Ilan, "Climate Risk, Insurance Premiums and the Effects on Mortgage and Credit Outcomes" | Dallas Fed WP 2505 (2025) | Premium hikes (2022–23) raised delinquency ~8%; projected +203k delinquent mortgages/yr through 2055; constrained borrowers hit hardest. |
| Keys & Mulder | NBER WP (2023–24) | Escrow-data evidence on the climate-driven insurance premium shock and its pass-through to homeowners. |
| Holtermans, Kok et al., "Climate risk and commercial mortgage delinquency" | J. Regional Science 2024 | Storm effects on CMBS delinquency last 4–8 quarters; office/retail worst. |
| Garbarino & Guin | J. Financial Intermediation 2021 (BoE) | After UK floods, lenders did *not* reprice mortgages or mark down collateral valuations — mispricing persists. |
| ECB WP 3036, "From flood to fire" | 2025 | Euro-area banks' pricing of physical risk in lending is weak and uneven. |
| ECB WP 3224, "Physical climate risk, credit risk and lending activity" | 2025 | Physical risk affects bank lending and credit risk in the euro area (AnaCredit-based). |
| BIS WP 1274, "Incorporating physical climate risks into banks' credit risk models" | 2025 | Supervisory synthesis: banks lack methods for chronic risk in IRB-type models. |
| Federal Reserve Bank of Kansas City WP; Richmond Fed brief on GSE flood exposure | 2024 | Flood exposure predicts worse loan and MBS performance; GSE books materially exposed through 2050. |
| Biswas, Hossain & Zink (Philadelphia Fed) | WP 2023 | California wildfires: property damage → delinquency; insurance moderates. |

### (b) Unresolved, and why

- **Chronic hazards — heat, drought, subsidence — vs credit outcomes: near white space.** The literature is overwhelmingly acute-event (flood/hurricane/wildfire) because events give clean diff-in-diff designs and FEMA declarations are convenient. An ECB-adjacent review explicitly notes *no paper* investigates drought/heat stress for SME lending. Heat → consumer credit delinquency: my searches found essentially nothing. Gap reason: chronic exposure needs long panels and continuous treatment definitions, not because data are missing (PRISM, Drought Monitor, ERA5 are public).
- **SME credit and physical risk.** Only a handful of papers (JRC "Flooded credit markets", ECB WP 3224, a 2025 IRFA paper on crop damage and small-business credit). Why: SME loan-level data are usually confidential (AnaCredit). But the **US SBA 7(a)/504 loan-level data (public, FOIA-released, with charge-off outcomes, geography, industry, 1991–present)** make this tractable — very few papers exploit it for climate.
- **LGD / loss severity under physical risk.** Almost everything measures delinquency/default probability. **Fannie Mae & Freddie Mac Single-Family Loan Performance datasets (public) include realized loss severities** — a large-sample "climate-LGD" paper (do losses-given-default differ in high-hazard areas, with/without NFIP coverage?) does not yet exist at scale.
- **Insurance-market feedback outside the US.** The US premium-shock → delinquency channel is now hot (Ge et al.; Keys–Mulder). The UK (Flood Re), Australia (northern cyclone pool), and EU equivalents are unstudied — partly data access, partly that US researchers got there first.
- **Adaptation and risk reduction in credit terms.** Whether elevation certificates, defensible space, retrofits earn cheaper credit: unknown. Data on adaptation are scattered — genuine data gap, but public EPC-style registers and FEMA mitigation grants (OpenFEMA) offer footholds.
- **NFIP Risk Rating 2.0 (2021–23 phase-in) as a premium-shock natural experiment on default** — surprisingly underexploited given OpenFEMA publishes policy-level premium data.

### (c) Tractable with public data

- **SBA loan-level + heat/drought/flood exposure** → SME PD and charge-off severity. High novelty, clean public data. Fit: JBF, J. Financial Stability, Energy Economics.
- **GSE loan performance + OpenFEMA (NFIP claims/policies, disaster declarations) + First Street aggregates** → climate-LGD and insurance-buffer heterogeneity. Fit: JBF, Real Estate Economics, JFS.
- **Risk Rating 2.0 premium shock → delinquency/prepayment** using GSE data. Fit: JFS/JBF.
- UK angle: EPC open register + Land Registry Price Paid + BoE/FCA aggregate arrears (property-level default data are the binding constraint in the UK — flag).

### (d) Crowded — avoid

- Hurricane/flood event → GSE mortgage delinquency diff-in-diff in the US Southeast. Several papers per year now.
- SLR capitalization into coastal house prices. Saturated.
- US premium-shock → delinquency *as such* (Ge et al. + Keys–Mulder own it); differentiate via LGD, non-US settings, or RR2.0 design.

---

## 3. ESG scores/disclosures, cost of debt, default prediction (incl. rating divergence)

### (a) Influential / recent papers

| Paper | Venue / year | One-line finding |
|---|---|---|
| Berg, Kölbel & Rigobon, "Aggregate Confusion" | Review of Finance 2022 | ESG rating correlations 0.38–0.71; divergence from measurement (56%), scope (38%), weights (6%); "rater effect". |
| Berg, Fabisik & Sautner | (2021 WP → published) | Refinitiv retroactively rewrote historical ESG data — replication hazard for every ESG-credit paper. |
| Avramov, Cheng, Lioui & Tarelli | JFE 2022 | ESG *uncertainty* raises required returns — the theoretical bridge to debt pricing. |
| Christensen, Serafeim & Sikochi | The Accounting Review 2022 | More disclosure → *more* ESG disagreement, not less. |
| Zhang et al., "Does ESG rating divergence affect the cost of corporate debt?" | Accounting & Finance 2025 | Divergence raises debt cost via information asymmetry; concentrated in weak-information firms (China). |
| "Beyond the Rating: How Disagreement Among ESG Agencies Affects Bond Credit Spreads" | Risks 2025 | Spread effect driven by E and S disagreement, not G. |
| Chen et al., "ESG Rating Uncertainty and the Cost of Debt Financing" | Int. J. Finance & Economics 2025 | Channels: credit risk and reputation. |
| "ESG performance and the cost of debt: evidence from the corporate bond market" | IRFA 2025 | Good ESG lowers spreads via financial risk, transparency, agency-cost channels. |
| Modified ESG-KMV default model | Int. Rev. Econ. & Finance 2026 | ESG-augmented structural default model (methodological). |
| Liu et al., ESG-driven deep learning distress prediction | IJFE 2025/26 | ML + ESG features improve distress prediction (representative of a large, mostly incremental strand). |

### (b) Unresolved, and why

- **China-centricity / external validity.** The divergence-→-cost-of-debt result is overwhelmingly Chinese A-share evidence (data availability + many domestic raters). US/EU replication with public-data raters is thin.
- **Divergence as errors-in-variables in *credit* models.** Berg et al. propose noise-correction (instrumenting one rater with others) for returns; nobody has done the attenuation-bias correction properly for default prediction or spread models. Method gap, not data gap.
- **Does E (or ESG) add incremental default-predictive power over fundamentals + Merton/Altman, out-of-sample, with honest benchmarks?** The ML strand rarely uses rigorous horse-races, rarely handles the Refinitiv-rewriting problem, and rarely uses true defaults (uses distress proxies). Public default outcomes exist: ESMA CEREP default statistics, UCLA-LoPucki successor bankruptcy data, ratings-based default flags.
- **Regulatory natural experiments.** CSRD (2024–25 first reports), ESMA ESG-rating regulation (2024), SEC climate-disclosure rule (adopted then stayed/withdrawn) create shocks to information environments; early papers only.
- **Greenwashing enforcement and debt costs** (SEC/DWS-type cases): case-study level only; a systematic events database would be new.

### (c) Tractable with public data

- Divergence measured from *public* sources (e.g., scraped MSCI headline ratings, Sustainalytics public scores, Refinitiv via academic access) is semi-public; the cleaner fully public route is **disclosure-based measures from EDGAR 10-K NLP** vs credit outcomes. Fit: JBF, JCF, British Accounting Review.
- CSRD first-wave disclosure shock → EU corporate bond spreads (public issuer reports + bond data via academic TRACE-equivalents/Refinitiv — flag partial access).
- ESG-in-default-prediction with CEREP/bankruptcy public outcomes and strict OOS design. Fit: European Journal of Operational Research (Q1, credit-scoring friendly), JBF.

### (d) Crowded — avoid

- "ESG score → cost of debt" simple panels, especially China A-share. Extremely saturated; desk-reject territory in Q1 finance unless the identification or data are genuinely new.
- Generic ML-plus-ESG bankruptcy prediction with off-the-shelf features. Hundreds exist; low marginal value without a methodological hook.

---

## 4. Climate stress testing & scenario analysis for banks

### (a) Influential / recent papers & documents

| Paper | Venue / year | One-line finding |
|---|---|---|
| Battiston, Mandel, Monasterolo et al. | Nature Climate Change 2017 | The founding climate stress-test: network amplification of transition shocks through financial exposures. |
| Vermeulen et al. (DNB "energy transition risk" stress test) | Ecological Economics 2021 | Disorderly-transition scenarios generate material bank capital hits. |
| Alogoskoufis et al. | ECB Occasional Paper 281 (2021) | Economy-wide top-down euro-area climate stress test (4m firms, 1,600 banks). |
| Acharya, Berner, Engle, Jung, Stroebel, Zeng & Zhao, "Climate Stress Testing" | Annual Review of Financial Economics 2023 / NY Fed SR 1059 | Framework critique: need market-based measures (CRISK), endogenous bank responses, plausible short-run channels. |
| Jung, Engle & Berner, "CRISK" | NY Fed SR 977 (2023; since published) | Market-based capital-shortfall measure under climate stress. |
| ECB 2022 SSM bottom-up climate stress test | 2022 | 60% of banks lacked climate stress frameworks; only ~20% used climate variables in loan granting. |
| Fed Pilot CSA | May 2024 | Six largest US banks: pervasive data gaps (real estate exposure, insurance, obligor transition plans); wide heterogeneity in modelling. |
| NGFS Phase V scenarios | Nov 2024 (+ short-term scenarios May 2025) | Seven pathways, three IAMs; first short-term (3–5yr) scenarios with sectoral/country financial-risk metrics. |
| Kotz, Levermann & Wenz damage function | Nature 2024 — **retracted 2025/26** | Underpinned Phase V physical damages; retraction forced NGFS to commit to a new methodology by end-2026 (see Bank Policy Institute critiques). |
| Trust et al., "The Emperor's New Climate Scenarios" | IFoA/Univ. Exeter 2023 | Financial-sector scenario results are "far too benign"; missing tipping points, second-order effects. |
| "Climate risk stress testing: a critical survey and classification" | Journal of Climate Finance 2025 | Taxonomy of ~all published approaches; flags scenario probability, validation, behavioural response as open. |
| BCBS WP 40; BIS FSI Insights 34 | 2021–24 | Supervisory syntheses of methods and their limitations. |

### (b) Unresolved, and why

- **The damage-function problem is now the single most cite-able methodological gap in the field.** The Kotz et al. retraction plus BPI critiques mean *every* NGFS-Phase-V-based credit-loss estimate rests on a discredited empirical foundation until the 2026 revision. Nobody has yet published a systematic **uncertainty quantification / model-averaging study of bank credit losses across damage-function specifications** (Nordhaus-DICE, Burke-Hsiang-Miguel, Kotz variants, Kahn et al.). Gap exists because the retraction is brand new and because it requires spanning climate econometrics and credit modelling — exactly a dual-background profile.
- **Validation and backtesting of climate stress models: nothing exists.** Ordinary stress tests are (weakly) backtested; climate stress tests never are. Even partial validation (did 2022 energy-shock realizations match disorderly-transition scenario predictions for sectoral PDs?) is unexplored. The 2022–23 European energy crisis is effectively an out-of-sample disorderly-transition mini-realization — a unique validation dataset that is public (sector default rates via CEREP, insolvency statistics via Eurostat).
- **Endogenous bank behaviour** (portfolio reallocation, repricing, credit rationing mid-scenario): acknowledged by Acharya et al., rarely modelled, because dynamic balance-sheet stress models are hard and supervisors mandate static balance sheets.
- **Short-term scenario design with compound/macro-financial shocks** (recession + transition + sovereign stress): NGFS May 2025 short-term scenarios were immediately criticized as "too simplistic" (Green Central Banking).
- **Scenario probabilities.** Scenarios are explicitly probability-free, which blocks expected-loss and capital applications; decision-theoretic treatments (robust control, ambiguity aversion applied to provisioning/IFRS 9 overlays) are embryonic.
- **Tipping points / non-linearities**: recognized blind spot (PRA), analytically hard, but reduced-form bounding exercises are feasible.

### (c) Tractable with public data

- Damage-function uncertainty → range of sectoral PD/EL outcomes: NGFS scenario data (public via IIASA), CMIP6/ERA5 (public), public macro data, CEREP default rates. Fit: J. Financial Stability, Ecological Economics, Energy Economics. **High timeliness through 2026–27.**
- Energy-crisis-as-validation study: Eurostat insolvencies, CEREP transitions, ECB/Bruegel energy price data. Fit: JFS, Energy Economics.
- IFRS 9 / provisioning under scenario ambiguity (theory + calibration): no confidential data needed. Fit: JBF.

### (d) Crowded — avoid

- Another stylized network-contagion climate stress model on EBA-disclosed exposures. Many exist; marginal value now low.
- Pure verbal critiques of NGFS without a constructive alternative — the niche is full (BPI, IFoA, Public Citizen).

---

## 5. Energy transition dynamics: stranded assets, carbon-price pass-through, utilities & fossil credit

### (a) Influential / recent papers

| Paper | Venue / year | One-line finding |
|---|---|---|
| Delis, de Greiff, Iosifidi & Ongena, "Being stranded with fossil fuel reserves?" | Financial Markets, Institutions & Instruments 2024 | Post-2015, banks price climate-policy exposure of fossil reserves into syndicated loan spreads — but only after Paris, and modestly. |
| Ivanov, Kruttli & Watugala, "Banking on Carbon" | Review of Financial Studies 2024 | Cap-and-trade policy shifts bank lending terms (shorter maturities, higher spreads) for high-carbon borrowers. |
| Sen & von Schickfus | JEEM 2020 | German utilities: markets priced stranded-asset risk only once compensation expectations collapsed. |
| Semieniuk et al. | Nature Climate Change 2022 | Stranded fossil assets → $ trillions of losses propagating to OECD investors via ownership chains. |
| "Ownership of power plants stranded by climate mitigation" | Nature Sustainability 2025 | Top 25 (mostly state-owned) owners hold up to $770bn stranded-plant risk at 1.5°C. |
| Apicella et al., "Carbon Pricing, Credit Reallocation, and Real Effects" | J. Money, Credit and Banking 2025/26 | EU ETS reform-driven price rise → banks reallocate credit; complements carbon pricing in cutting intensity. |
| Le Guenedal & co-authors (transition-matrix sensitivity; scenario-uncertainty debt pricing) | 2023–2025 (incl. Mathematical Finance 2025) | Carbon-price paths → rating-transition-matrix shifts concentrated in utilities/materials/energy. |
| IMF WP 2023 (carbon shocks & default dynamics) | 2023 | Sectoral PD impacts of carbon shocks (see §1). |
| "Stranded Assets: Research Gaps and Implications for Climate Policy" | Rev. Environmental Economics & Policy 2023 | Agenda-setting review: measurement, ownership, and financial-transmission gaps. |
| Ramirez, "Issuers Reach for Features when Spreads are High" | Critical Finance Review (forthcoming 2025) | Issuance-timing behaviour interacts with green features (bridges to §6). |

### (b) Unresolved, and why

- **Carbon-cost pass-through heterogeneity → credit outcomes.** IO literature measures pass-through; credit literature assumes it. Firms that can pass carbon costs through suffer little PD impact — no paper builds pass-through-adjusted transition PDs empirically. Reason: needs product-market data; but **regulated utilities are the tractable case** (public tariff filings, EIA/FERC data, EUTL emissions, public financials).
- **Ex-post validation of stranded-asset predictions with realized credit events.** The US coal wave (Peabody, Murray, Arch…), PG&E (a *physical-risk* bankruptcy), and 2023–25 renewables insolvencies are public-record credit events; no systematic study asks whether transition-risk metrics predicted these defaults/recoveries. Bankruptcy dockets (PACER), rating histories, and bond prices around default are accessible.
- **EU ETS2 (buildings/transport, 2027) anticipation effects** on exposed SMEs' and households' credit — forward-looking, unstudied, high policy value.
- **Policy-reversal asymmetry** (see §1): utilities/renewables credit under *support withdrawal* (IRA rollback) — new territory; existing transition-risk metrics assume the wrong sign.
- **State-owned enterprise stranding and sovereign contingent liabilities**: Nature Sustainability 2025 quantifies exposure, but the fiscal/sovereign-credit transmission (e.g., Pemex-style) is under-modelled.

### (c) Tractable with public data

- Utilities deep-dive: EUTL verified emissions + free allocation, EIA/FERC, published tariffs, rating actions, bond yields (semi-public). Fit: Energy Economics, Energy Policy, JBF.
- Coal/fossil default-and-recovery forensic study from public bankruptcy records: novel LGD angle. Fit: JBF, J. Corporate Finance.
- ETS2 exposure mapping → SME/household credit vulnerability (Eurostat + EUTL + HBS microdata). Fit: Energy Economics, Ecological Economics.

### (d) Crowded — avoid

- "Do banks lend less to fossil fuels after Paris/GFANZ?" — syndicated-loan divestment papers are abundant (and DealScan is proprietary anyway).
- Aggregate stranded-asset valuation exercises (Carbon Tracker-style) without credit transmission — grey literature owns this.

---

## 6. Green bonds / sustainability-linked debt: greenium, covenants, default performance

### (a) Influential / recent papers

| Paper | Venue / year | One-line finding |
|---|---|---|
| Zerbib | JBF 2019 | Greenium ≈ −2bp; small but real. |
| Larcker & Watts | J. Accounting & Economics 2020 | In munis, "greenium is essentially zero" when truly matched. |
| Flammer | JFE 2021 | Green bonds as credible signals; post-issuance environmental improvement. |
| Baker, Bergstresser, Serafeim & Wurgler | (NBER → Annual Review 2022) | US green bond pricing and ownership clienteles. |
| Kölbel & Lambillon, "Who Pays for Sustainability?" | 2022/23 (SSRN; widely cited) | SLB issuers earned ~29bp premium > expected penalties — a "free lunch"; premium bigger for callable bonds. |
| Berrada, Engelhardt, Gibson & Krueger | (2022 WP → published) | SLB step-up penalties frequently too low; misaligned incentives. |
| Barbalau & Zeni | 2025 (top-journal WP/forthcoming) | Security-design theory: manipulable issuers self-select into contingent (SLB) structures. |
| World Bank, "Structural Loopholes in Sustainability-Linked Bonds" | 2024/25 | Call-before-step-up, late target dates, weak KPIs documented at scale. |
| "Do sustainability-linked bonds reward greater sustainability by design?" | Energy Economics (2026, in press) | Pricing does not consistently reward stronger designs. |
| "Design of sustainable performance targets: mitigating greenwashing in SLLs" | JBF/Energy Economics-family 2025 | Weak SPTs = new greenwashing margin; SLL issuance fell ~32% H1 2024 amid scrutiny. |
| HEID WP 16-2025, "The Sovereign Greenium: Big Promise but Small Price Effect" | 2025 | Sovereign greeniums are 1–10bp; larger in EMs. |
| Lansink et al. | CSR & Environmental Management 2025 | SLB interest-rate advantage faded after 2022. |
| PRISMA review of green debt (80 studies) | Management Review Quarterly 2025 | Synthesis across GB/GL/SLB/SLL: greenium 1–63bp, heterogeneous; ESG-improvement evidence mixed. |

### (b) Unresolved, and why

- **Default and credit performance of green vs conventional debt: no systematic evidence.** The market was too young; that excuse is expiring — China's green-bond defaults, US renewables bankruptcies, and 10+ years of seasoning now permit a first "do green bonds default less / recover more?" study. Data hurdle: default lists are constructible from public sources (rating agency default studies, Chinese bond default databases partially public).
- **SLL/SLB covenant and KPI design at contract level.** DealScan flags "sustainability-linked" but not KPI content. **US credit agreements are filed as EDGAR exhibits — NLP extraction of margin ratchets, KPI types, step-up/step-down sizes, verification clauses is fully public-data feasible and essentially unexploited academically.**
- **Post-issuance outcomes: target achievement, step-up trigger rates, and the call-before-test loophole.** World Bank documented the loopholes structurally; nobody has assembled the *realized* record (what fraction of SLBs missed SPTs? what fraction were called just before observation dates?). Prospectuses and issuer sustainability reports are public.
- **Sovereign SLBs** (Chile, Uruguay): n is small but growing; design-vs-pricing analysis is early.
- **Do lenders enforce?** SLL margin adjustments are private; the EDGAR-exhibit subsample makes partial observation possible — a genuine originality niche.

### (c) Tractable with public data

- EDGAR credit-agreement NLP → first academic taxonomy of SLL contract design + pricing/amendment outcomes. Fit: J. Corporate Finance, JBF, Management Science (contract design).
- SLB "loophole realization" study: prospectuses + call notices + SPO reports. Fit: JBF, Energy Economics, JFS (greenwashing/financial-stability angle).
- Green vs brown default/recovery from public default records. Fit: JBF.

### (d) Crowded — avoid

- Another greenium estimate with matching — the PRISMA review counts 80 studies. Only new market segments (sovereign SLBs, transition bonds, EM local-currency) or new identification justify entry.
- Announcement-effect event studies of green bond issuance on stock prices. Saturated.

---

## 7. Energy poverty, energy prices, and household credit distress

### (a) Influential / recent papers

| Paper | Venue / year | One-line finding |
|---|---|---|
| CEPR DP19972, "Household-Level Responses to the European Energy Crisis" | 2025 (Finnish registry data) | Low-income households lacked adjustment margins → payment defaults rose; leveraged middle-income households also defaulted (liquidity constraint channel). |
| O'Connell, Levell & Smith, "Distributional effects of the European energy crisis" | 2024 (Yale/IFS WP) | Losses up to 11% of income; regressive incidence. |
| IFS WP 2025/03 (welfare effects of relief packages) | 2025 | Relief packages offset ~half of losses; poorly targeted. |
| Giometti et al., "Energy Prices, Credit Risk, and Bank Lending Dynamics" | CEPR WP 2026 | Energy price shocks propagate to credit risk and bank lending (firm side). |
| Guin & Korhonen, "Does energy efficiency predict mortgage performance?" | BoE SWP 852 (2020) | Energy-efficient properties have ~18% lower arrears than inefficient ones, not explained by borrower income. |
| Billio et al., "Risk differentials between green and brown assets?" | Economics Letters 2022 | EPC-linked risk differentials in Dutch/EU mortgage data. |
| Energy affordability/arrears evidence base: Ofgem (GB debt at record £3.85bn), NEADA (US arrears $21bn, 21m households), Consumer Scotland tracker | 2024–25 | Utility arrears at record levels post-crisis — the raw material for credit-distress research. |
| "Energy Poverty as a Structural Trap" | arXiv 2025 | Housing-efficiency non-convexities trap households — mechanism paper. |
| Demand-system analysis of EU energy price shocks on vulnerable households | Energy Economics 2026 | Regressive exposure via consumption baskets. |

### (b) Unresolved, and why

- **The energy-poverty literature (Ecological Economics / Energy Policy) and the household-finance literature (JBF / RFS) barely cite each other.** Energy poverty is measured with deprivation indicators (10% rule, LIHC, self-reported cold homes); household credit research uses arrears/scores. Almost no paper models *formal credit distress* (mortgage/consumer arrears, insolvency) as an outcome of energy poverty or energy price shocks, outside the single Finnish registry paper. Why: registry-grade linked data are rare; but **EU-SILC public microdata contain BOTH utility-bill arrears AND mortgage/rent arrears AND ability-to-keep-home-warm** — a panel bridge nobody has fully exploited.
- **Utility arrears as "shadow debt".** $21bn of US utility arrears sits outside credit-risk models until sent to collections. Dynamics (utility arrears → collections → credit-score damage → credit rationing) are undocumented. Partly data (credit-bureau panels are restricted), but CFPB complaints data, state PUC disconnection statistics, and survey microdata (SHED) are public.
- **Causal effect of energy-efficiency retrofits on default** — Guin–Korhonen is correlational; retrofit-subsidy natural experiments (ECO scheme waves, Superbonus 110% in Italy) unexploited for credit outcomes.
- **Prepayment meters / disconnection policy shocks** (GB 2023 forced-PPM moratorium) → distress substitution: unstudied.
- **ETS2 (2027)**: prospective household bill shock in the EU — distributional credit-risk modelling ahead of implementation would be first-mover.
- **Heat + energy costs jointly** (cooling poverty) → arrears in Southern Europe/US Sunbelt: white space (my searches found no direct study of heat → consumer credit delinquency).

### (c) Tractable with public data

- EU-SILC longitudinal microdata: energy poverty → housing/credit arrears transitions across 30 countries, energy-crisis diff-in-diff. **Excellent Ecological Economics / Energy Economics fit; user's profile is ideal.**
- England/Wales **EPC open register (property-level, downloadable)** + Land Registry + possession-claims statistics (MoJ, district level): energy efficiency and mortgage distress. Fit: Energy Economics, Urban Studies-adjacent, JBF (with stronger identification).
- Understanding Society (UK) / SHED (US) for household-level energy burden → missed payments. Fit: Ecological Economics.
- ETS2 exposure micro-simulation: HBS + EUTL + price scenarios. Fit: Energy Policy/Energy Economics.

### (d) Crowded — avoid

- Yet another descriptive energy-poverty index or determinants study — Energy Policy is saturated with these; the *credit-distress outcome* is precisely what differentiates.
- Macro pass-through of energy prices to inflation/consumption — well-tilled by central banks.

---

## 8. Emerging: biodiversity/nature risk, carbon-market integrity, climate litigation

### (a) Influential / recent papers

| Paper | Venue / year | One-line finding |
|---|---|---|
| Giglio, Kelly, Kuchler & Stroebel, "Biodiversity Risk" | 2023 (NBER WP; since published) | News-based & 10-K biodiversity-risk measures; partial pricing in equities. |
| Garel, Romec, Sautner & Wagner, "Do investors care about biodiversity?" | Review of Finance 2024 | Biodiversity footprint priced only after Kunming/COP15 policy salience. |
| Soylemezgil & Uzmanoglu, "Biodiversity Risk in the Corporate Bond Market" | SSRN 2024 (→ journal) | Post-COP15, 1 s.d. higher biodiversity footprint ↔ ~7% higher bond spreads. |
| Coqueret et al. / GDELT acute-event studies | 2024–25 | Acute biodiversity events widen bond spreads in high-impact sectors. |
| "When Nature Counts: Corporate Biodiversity Attention and Access to Bank Finance" | Business Strategy & Environment 2025/26 | Biodiversity exposure ↔ wider loan spreads. |
| Mies et al., "Sovereign biodiversity loss drivers and financial stability" | J. Industrial Ecology 2025 | Biodiversity loss drivers raise systemic-risk measures (SRISK/SES); sovereign CDS respond to biodiversity news where ecosystems are depleted. |
| Giglio, Kelly, Stroebel & co., "Nature and Biodiversity Loss: A Research Agenda for Financial Economics" | J. Financial Intermediation-adjacent agenda piece 2024/25 | Explicit open-questions list — cite for gap justification. |
| Sato, Setzer et al., "Impacts of climate litigation on firm value" | Nature Sustainability 2024 | Filings/unfavourable decisions → −0.41% abnormal returns. |
| ECB WP 3087, "The impact of climate litigation risk on firms' cost of bank loans" | 2025 | Sued firms pay significantly higher loan spreads, more so with poor E-performance. |
| Probst et al. | Nature Communications 2024 | Meta-analysis of ~1bn offsets: <16% represent real emission reductions. |
| West et al. (REDD+); "Demand for low-quality offsets" | Science 2023; Nature Comms 2024 | REDD+ over-crediting up to 13:1; major buyers systematically choose low-quality credits. |
| FSB Stocktake on Nature-related Risks; NGFS nature-scenario framework; DNB "Indebted to Nature" | 2024–25; 2020 | Supervisory agenda: dependency measurement (ENCORE) and exposure mapping. |

### (b) Unresolved, and why

- **Nature/biodiversity → *credit* risk is embryonic (5–10 papers vs hundreds for climate).** Almost all pricing work uses *impact/footprint* measures; **dependency** (firms' reliance on ecosystem services — pollination, water, soil) is the economically prior channel and is essentially untested in credit markets. Why: dependency measurement is new; but **ENCORE is public**, and sector-level dependency × geography × credit outcomes is feasible.
- **Sovereign nature-dependence and debt sustainability** (ecosystem collapse as a fiscal shock — extending the World Bank/DNB logic with pricing evidence): 1–2 papers; public data (World Bank, ENCORE, sovereign yields) suffice.
- **Climate litigation as a credit factor: exactly one systematic paper (ECB WP 3087, loans).** Bonds, CDS, ratings, and *sovereign* litigation (Urgenda-style) are open. The **Sabin Center litigation database is public and hand-matchable** — early-mover territory with a running head start before it standardizes.
- **Carbon-market integrity → corporate risk transfer.** If <16% of offsets are real, firms relying on offsets for transition plans carry hidden transition risk; no paper links offset-portfolio quality (Berkeley Voluntary Registry Offsets Database — public) to credit spreads/ratings or to greenwashing-litigation exposure. Gap exists because the integrity evidence (2023–24) is newer than any credit-finance response.
- **Article 6 / compliance-market linkage risks** and CBAM interactions: mostly legal/grey literature.

### (c) Tractable with public data

- Litigation → bond spreads/rating actions: Sabin database + public rating actions + (semi-public) bond data. Fit: JFS, JBF, JEEM.
- ENCORE dependency × sector credit outcomes (EU/US): fully public. Fit: Ecological Economics (very strong fit), JFS.
- Offset-quality exposure index from Berkeley database + firm disclosures → market/credit responses. Fit: Energy Economics, Nature-adjacent interdisciplinary.

### (d) Crowded — avoid (or race)

- COP15 event studies on biodiversity footprints — filling fast (equities done; bonds nearly done).
- Descriptive TNFD-adoption/disclosure-determinants papers — accounting journals are flooding this.

---

## Cross-cutting public-data inventory (feasibility backbone)

| Dataset | Access | Enables |
|---|---|---|
| Fannie Mae / Freddie Mac Single-Family Loan Performance (incl. loss severities) | Free registration | Mortgage PD **and LGD** studies (§2) |
| SBA 7(a) & 504 loan-level (charge-offs, geography, industry, 1991–) | Public (FOIA release) | SME climate-credit studies (§2) |
| OpenFEMA: NFIP policies & claims, disaster declarations, mitigation grants | Public | Insurance-buffer, RR2.0, adaptation (§2) |
| HMDA | Public | Credit supply/origination responses |
| EPA GHGRP; EU ETS EUTL (verified emissions, free allocation); E-PRTR | Public | Disclosed-emissions credit studies; utilities pass-through (§1, §5) |
| ESMA CEREP (rating actions, transitions, defaults) + agency press releases | Public | Rating-behaviour NLP; default rates for validation (§1, §3, §4) |
| SEC EDGAR (10-Ks, credit agreements, prospectuses) | Public | Disclosure NLP; **SLL covenant extraction** (§3, §6) |
| NGFS scenario database (IIASA), CMIP6/ERA5/PRISM/Drought Monitor | Public | Stress-test methodology work (§4); chronic-hazard exposure (§2) |
| EU-SILC; HBS; Understanding Society; SHED | Public/registered research access | Energy poverty → credit distress (§7) |
| England & Wales EPC open register; HM Land Registry Price Paid; Ofgem debt data | Public | Energy efficiency × housing credit (§7) |
| Sabin Center Climate Litigation database | Public | Litigation-credit studies (§8) |
| Berkeley Voluntary Registry Offsets Database; Verra/Gold Standard registries | Public | Offset-integrity credit studies (§8) |
| ENCORE; GBIF | Public | Nature-dependency credit studies (§8) |
| Eurostat insolvencies; national bankruptcy dockets (PACER) | Public/low-cost | Default & recovery forensics (§4, §5) |
| **Not public (avoid designs that require them):** DealScan, AnaCredit, Orbis, Moody's URD, credit-bureau panels, Bloomberg/Refinitiv terminals (partial academic access possible — treat as risk) | — | — |

---

## Ranked shortlist: most promising publishable gaps (impact × public-data tractability × publishability)

1. **Chronic physical risk (heat/drought) and SME credit risk using SBA loan-level data.** Explicitly flagged white space; clean public data with realized charge-offs; Q1 targets JBF/JFS/Energy Economics.
2. **Climate-LGD: loss severities in high-hazard areas (GSE loss data × OpenFEMA × insurance status).** LGD is the acknowledged missing parameter across all reviews; first-mover with large-N public data.
3. **Damage-function uncertainty and the credibility of climate stress tests (post-Kotz-retraction).** Bound bank credit losses across damage functions; perfectly timed against NGFS's end-2026 revision; JFS/Ecological Economics.
4. **Validating transition scenarios against the 2022–23 energy crisis** (realized sectoral defaults vs disorderly-scenario predictions). First backtest in the literature; public Eurostat/CEREP data.
5. **SLL/SLB contract design and post-issuance performance via EDGAR NLP** (KPI taxonomy, ratchet sizes, call-before-test opportunism, SPT achievement rates). Public contracts; JCF/JBF/Management Science.
6. **Energy poverty → household credit distress (EU-SILC panel; UK EPC register × arrears; ETS2 forward simulation).** Bridges two non-communicating literatures; ideal for Ecological Economics/Energy Economics and the user's background.
7. **Climate litigation risk in debt markets beyond loans** (bonds, ratings actions, sovereigns) using the Sabin database. One ECB paper exists; the rest of the space is open for ~2 more years.
8. **Policy-reversal transition risk (IRA rollback natural experiment; two-sided transition-risk modelling).** Novel sign-of-shock; ratings/bond evidence; Energy Economics/JFS.
9. **Insurance-market feedback outside the saturated US core** (Risk Rating 2.0 design; UK/EU/Australia pools) — strong but data-riskier outside the US.
10. **Nature-dependency (ENCORE) and sovereign/corporate credit** — high risk, high reward; embryonic field, public data, Ecological Economics fit.

**Explicit avoid-list (saturated):** generic carbon-intensity × spread panels; Paris event studies; China ESG-cost-of-debt panels; another greenium estimate; SLR house-price capitalization; descriptive energy-poverty indices; stylized network climate stress tests; TNFD disclosure-determinants papers.
