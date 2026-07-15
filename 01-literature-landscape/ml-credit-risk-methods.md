# ML / Data Science Methods for Credit Risk & Energy-Sustainability Analytics

## Literature Landscape and Open Research Gaps (2023–2026)

**Prepared:** July 2026 · **Purpose:** Methodological leg of the PhD-by-publication programme (energy/sustainability × credit risk × data science). All gaps assessed for feasibility with **publicly available data only** and Q1-journal publishability.

**Target venues referenced throughout:** European Journal of Operational Research (EJOR), Journal of Banking & Finance (JBF), International Journal of Forecasting (IJF), Expert Systems with Applications (ESWA), Machine Learning / JMLR, Energy Economics, Journal of Financial Stability, Quantitative Finance.

---

## 1. Interpretable / Explainable ML for Credit Scoring

### (a) Key recent papers

- **Chen, Calabrese & Martin-Barragán (2024), EJOR 312(1)** — "Interpretable machine learning for imbalanced credit scoring datasets": interpretability metrics degrade differently from AUC under class imbalance; interpretability must be evaluated, not assumed.
- **Borgonovo, Plischke & Rabitti (2024), EJOR 318(3)** — "The many Shapley values for explainable AI: a sensitivity analysis perspective": there is no single "SHAP"; different value functions give materially different attributions — a formal critique highly citable in credit applications.
- **Ballegeer, Bogaert & Benoit (2025), EJOR 326(3)** — "Evaluating the stability of model explanations in instance-dependent cost-sensitive credit scoring": explanations are unstable precisely where cost-sensitivity matters; stability is a first-class evaluation criterion.
- **BIS FSI Occasional Paper No. 24 (2024)** — "Managing explanations: how regulators can address AI explainability": regulators' menu of options; notes SHAP/feature importance are the dominant industry tools (echoed by the **Bank of England/FCA 2024 ML survey**).
- **EBA Discussion Paper on ML for IRB models (2021) + Follow-up Report (2023)**: sets supervisory expectations — complexity must be justified by benefit; avoid excessive drivers; explainability tooling required. **ECB Guide to Internal Models (July 2025 revision)** now explicitly addresses ML in IRB contexts; **CRR3 (in force 1 Jan 2025)** reshapes the internal-model perimeter.
- **Counterfactual explanations with multiple properties in credit scoring (IEEE Access, 2024)** and **ElliCE (2026, arXiv)** — provably robust algorithmic recourse via Rashomon sets: recourse robustness (does the advice survive model retraining?) is the new frontier.
- **Monotonic neural networks for credit scoring (2025)**: monotonicity constraints cost little accuracy and buy regulatory-aligned behaviour.
- Background anchor: **Rudin (2019, Nature MI)** — inherently interpretable models for high-stakes decisions; still the intellectual fault line the field argues over.

### (b) Unresolved gaps and why they persist

1. **No regulator-aligned evaluation framework for explanations in credit.** Papers report SHAP plots; almost none evaluate explanations against the criteria EBA/ECB actually articulate (stability, plausibility, human usability, consistency with economic priors). Persists because ML authors don't read supervisory texts and regulatory authors don't run experiments. A paper operationalising the EBA follow-up report's expectations as a quantitative test battery (on public loan data) is genuinely open and sits perfectly in EJOR/JBF.
2. **The disagreement problem in credit specifically.** Documented generically (2024–26 XAI literature) but not systematically for PD/LGD models: when SHAP, LIME, counterfactuals and permutation importance disagree on a rejected applicant, which is "the" adverse-action reason? Persists because it requires both XAI method depth and credit-domain framing.
3. **Recourse under distribution shift**: counterfactual advice ("raise income by X") given today may be invalid after model retraining or a macro regime change. Only just emerging (ElliCE, CONFEX).
4. **Explainability for survival/lifetime-PD models** (IFRS 9): essentially untouched — XAI research targets binary classifiers, IFRS 9 needs term-structure explanations.

### (c) Tractability with public data
High. Fannie Mae / Freddie Mac loan-level data, HMDA, and even German/Taiwan UCI sets suffice for method papers; the contribution is the evaluation framework, not the data.

### (d) Crowded — avoid
"We trained XGBoost and explained it with SHAP" on any public dataset is **dead** (dozens of ESWA/Journal of Forecasting papers, 2020–2025). Also saturated: generic XAI surveys; LIME-vs-SHAP comparisons without a stability/faithfulness metric contribution.

---

## 2. ML for PD / LGD / EAD with Public Loan-Level Data; Survival & Competing Risks

### (a) Key recent papers

- **ESWA (2024), art. 123607** — "Probability of default for lifetime credit loss for IFRS 9 using machine learning competing-risks survival analysis models": ML competing-risks (default vs prepayment) for lifetime ECL; random survival forests and deep competing-risk models beat Cox and Fine–Gray on large US mortgage data.
- **"Approaches for modelling the term-structure of default risk under IFRS 9: a tutorial using discrete-time survival analysis" (arXiv 2507.15441; Int. J. Data Science & Analytics, 2026)** — discrete-time hazards with time-varying covariates as the pragmatic IFRS 9 workhorse.
- **Journal of Risk Model Validation (2024/25)** — "Machine learning prediction of LGD in GSE residential mortgages": CatBoost/LightGBM best on 2012–2018 GSE conforming loans; MTM-LTV, unpaid balance and servicer effects dominate.
- **"LGD prediction under measurement-induced mixture distributions" (arXiv 2511.11596, 2025)**: LGD R² sits at 0.04–0.43 vs 0.70+ for PD partly because recorded LGD is a measurement-induced mixture — an information-theoretic ceiling argument.
- **"A spatio-temporal machine learning model for mortgage credit risk" (arXiv 2410.02846, 2024)**: spatial dependence in defaults materially improves portfolio-level loss estimates on GSE data.
- **"Incorporating data drift to perform survival analysis on credit risk" (arXiv 2601.20533, 2026)**: joint modelling of drift and survival for mortgages.
- **Freddie Mac Single-Family Loan-Level Dataset** now spans ~55M mortgages, 1999–2025Q3, monthly performance including actual-loss fields — covers GFC *and* COVID *and* the 2022–24 rate shock.

### (b) Unresolved gaps and why they persist

1. **LGD and EAD are dramatically under-studied relative to PD.** The GSE datasets contain actual-loss components (foreclosure costs, recoveries, taxes) that few papers exploit; the mixture/censoring structure of LGD is an open modelling problem (two-stage, beta-mixture, quantile, and now information-theoretic approaches all partial). Persists because LGD is statistically ugly (mass points at 0/1, measurement noise, long resolution lags) and PD papers are easier.
2. **Dynamic survival ML with time-varying macro covariates + landmarking** for lifetime PD: Dynamic-DeepHit-style models exist in biostatistics but have barely crossed into credit; calibration of ML survival curves (not just discrimination/C-index) is almost never reported — yet calibration is exactly what ECL accounting needs.
3. **Competing risks beyond default/prepayment** (modification, forbearance — COVID-era forbearance is visible in GSE data and largely unexploited as a treatment/competing event).
4. **EAD with public data is nearly impossible** (no public revolving-credit line data) — honest to acknowledge; a gap that persists for data reasons, not a good PhD target.

### (c) Tractability
Excellent — this is the best-served area publicly: Fannie Mae Single-Family + Freddie Mac datasets (mortgages, with losses), and for corporates, Compustat-free alternatives (SEC EDGAR financials + Moody's DRD is not public, but UCLA-LoPucki bankruptcy data and SEC filings are).

### (d) Crowded — avoid
**Confirmed: "yet another XGBoost vs logistic regression on LendingClub" is dead.** LendingClub (~2.9M loans, 140 vars) has powered hundreds of papers; also note LendingClub stopped publishing data (platform closed retail notes in 2020), so the sample ends ~2020 and referees increasingly flag it as stale and survivorship-quirky. German Credit / Give-Me-Some-Credit / Home Credit Kaggle comparisons are equally saturated. Simple classifier-comparison papers on GSE data are also becoming crowded — the marginal contribution must be structural (survival, competing risks, spatial, drift, LGD decomposition).

---

## 3. Fairness, Bias and Algorithmic Discrimination in Credit (incl. energy angle)

### (a) Key recent papers

- **Kozodoi, Jacob & Lessmann (2022), EJOR** — the canonical profit-vs-fairness assessment; recommends *separation* as the criterion fitting credit's asymmetric costs. Still the baseline everything cites.
- **Hurlin, Pérignon & Saurin — "The Fairness of Credit Scoring Models"** (Management Science, 2024): fairness diagnostics + identification of which variables drive unfairness.
- **"An experimental study on fairness-aware ML for credit scoring" (arXiv 2412.20298, 2024/25)**: systematic benchmark of pre-/in-/post-processing mitigators on credit datasets.
- **"Decomposing Discrimination: Causal Mediation Analysis for AI-Driven Credit Decisions" (arXiv 2603.27510, 2026)**: on 89k HMDA NY 2022 applications, ~77% of the 7.9pp racial denial gap flows through financial mediators (DTI, score, income, LTV); ~23% lower-bound direct effect — a template for causal fairness on *real* public data.
- **Systematic review, 414 articles 2013–2024 (J. Risk & Financial Management, 2025)**: **no study operationalises counterfactual fairness on real credit data** — an explicit, citable gap statement.
- **"The Fair Lending Model: how the longest-running algorithmic fairness programs work in practice" (arXiv 2606.02957, 2026)**: US fair-lending compliance as installed practice vs academic fairness metrics.
- **CFPB (Aug 2024)**: "no exceptions to federal consumer financial protection laws for new technologies"; disparate-impact liability attaches to the *choice* to use an ML tool.
- Energy angle: **Billio et al. / Dutch-mortgage strand (J. Real Estate Fin. Econ.)** — energy-efficient buildings associate with lower default; **Cocco, Mendes & Naaraayanan, "Green Mortgages" (2025/26 WP)** — pricing and selection in green mortgage products; UK market commentary shows lenders refusing sub-E EPC properties, with the burden falling on poorer owners.

### (b) Unresolved gaps and why they persist

1. **Counterfactual/causal fairness on real credit data** — flagged as unoperationalised by the 2025 systematic review. Persists because causal graphs for credit are contested and protected attributes are missing from most datasets; HMDA (which has race/ethnicity/sex) is the one public exception — the 2026 mediation paper shows the door is open, and extensions (intersectionality, time, pricing not just approval) are wide open.
2. **The green-lending fairness question is essentially unstudied quantitatively.** As EPC/energy-efficiency criteria enter underwriting (UK lender policies 2024–26; EU EPBD trajectory), low-EPC housing correlates with low-income and minority neighbourhoods → an emergent, *measurable* disparate-impact channel. Nobody has quantified "green redlining." Persists because it needs someone fluent in both energy-performance data and fair-lending econometrics — precisely this programme's intersection. UK: open EPC register + product-level lending criteria; US: HMDA + energy-cost burden data (DOE LEAD tool) + climate-risk overlays.
3. **Fairness under distribution shift / lifecycle**: fairness is certified at training time and silently decays; "Fair and Explainable Credit Scoring under Concept Drift" (arXiv 2511.03807, 2025) is an early mover — room for rigorous treatments.
4. **Fairness in survival/lifetime PD models** (fair hazards, fair ECL) — near-zero literature.

### (c) Tractability
Good via **HMDA** (only large public dataset with protected attributes + pricing), UK EPC open register, DOE LEAD. Weakness: HMDA lacks credit scores and performance outcomes (approval/pricing fairness yes; default-outcome fairness no).

### (d) Crowded — avoid
Fairness-metric zoo comparisons on German Credit/COMPAS-style toy data; "we applied reweighing and improved demographic parity" pipelines; generic fairness surveys (multiple 2025 systematic reviews already exist).

---

## 4. Uncertainty Quantification, Conformal Prediction and Calibration

### (a) Key recent papers

- **Angelopoulos et al., "Conformal Risk Control" (ICLR 2024)** and the broader 2024–26 CP literature (conditional coverage evaluation frameworks, CP under Lévy–Prokhorov distribution shifts, selective conformal risk control) — the methodological toolbox is mature and fast-moving.
- **CONFEX (arXiv 2510.19754, 2025)** — uncertainty-aware counterfactual explanations with conformal guarantees: first serious CP × recourse bridge.
- **"Conformal prediction for electricity price forecasting in day-ahead and balancing markets" (arXiv 2502.04935, 2025)** — CP already landing in energy forecasting (relevant to sub-area 8).
- **Comprehensive review of classifier probability calibration metrics (arXiv 2504.18278, 2025)**; work reassessing ECE's pathologies (2024).
- Legacy: **Calibration of ML classifiers for PD modelling (arXiv 1710.08901)** — notable mostly for how *little* has followed it in credit.
- Survey evidence (my searches, July 2026): **no visible body of Q1 papers applying conformal prediction to PD/LGD** — repeated targeted searches surface CP methodology and credit modelling as separate literatures.

### (b) Unresolved gaps and why they persist

1. **Conformal prediction for credit risk is close to virgin territory.** Concrete openings: (i) *conformal PD sets under covariate shift* (macro-regime-weighted CP; exchangeability is exactly what breaks in credit — and CP-under-shift theory from 2024–25 provides the tools); (ii) *conformalised survival analysis for lifetime PD* (conformal survival bands exist in biostatistics, unapplied to IFRS 9 ECL); (iii) *conformal LGD regression* (interval predictions for a mixture-distributed target); (iv) *group-conditional coverage as a fairness guarantee* (equal coverage across protected groups — connects sub-areas 3 and 4); (v) *reject-option lending*: abstention with coverage guarantees, priced against the cost of manual review. Persists because CP researchers use image/text benchmarks and credit researchers report AUC/Gini, not coverage; the exchangeability violation in panel loan data is a genuine technical (hence publishable) obstacle.
2. **Calibration of ML PD models is treated as an afterthought** (Platt/isotonic bolted on), yet miscalibration flows directly into capital and ECL. Nobody has quantified the *capital-requirement impact* of ML miscalibration vs classical models on public GSE data — a regulator-relevant, computable question.
3. **UQ for the model, not just the prediction**: Bayesian/ensemble epistemic uncertainty for low-default portfolios remains thin.

### (c) Tractability
Excellent — CP is a wrapper; GSE/HMDA/UCI data all work; time-split designs on 1999–2025 GSE data give natural shift experiments. Compute-light. **Probably the highest (impact × tractability ÷ crowding) area in this whole document.**

### (d) Crowded — avoid
Pure CP methodology without a domain hook (the ML venues are saturating); ECE-metric horse races.

---

## 5. Dataset Shift, Non-Stationarity, Macro Shocks, OOD Detection

### (a) Key recent papers

- **"Incorporating data drift to perform survival analysis on credit risk" (arXiv 2601.20533, 2026)** — dynamic joint modelling of drift + survival on mortgages.
- **Regime-switching credit-risk forecasting for consumer finance (Preprints 2026)** — 3.8M accounts, 27 macro indicators, 2016–2024; regime states cut MAE 22.7%.
- **"Managing dataset shift by adversarial validation for credit scoring" (arXiv 2112.10078)** — earlier but still the reference for shift detection in credit features.
- **"Fair and explainable credit scoring under concept drift" (arXiv 2511.03807, 2025)**.
- **"Evidence sufficiency under delayed ground truth: proxy monitoring for risk decision systems" (arXiv 2604.15740, 2026)** — the delayed-label problem, chronically ignored in academic credit ML.
- **Conformal prediction under distribution shift** strand (2025–26) — the theoretical machinery.
- ECB WP 3036 — **"From flood to fire: is physical climate risk taken into account in banks' residential lending?"** — regulator-side evidence that climate-driven regime change is now a supervisory concern for retail credit.

### (b) Unresolved gaps and why they persist

1. **No public benchmark for temporal/regime OOD in credit.** Vision has WILDS; credit has nothing, despite GSE data spanning three distinct crises (GFC 2008, COVID 2020, rate shock 2022–24). A curated "CreditShift" benchmark — fixed splits by regime, standardised metrics (AUC decay, calibration decay, coverage decay), baseline zoo — would be heavily cited and is pure engineering + careful design. Persists because benchmark-building is undervalued by tenure committees but *not* by citation counts (cf. WILDS, TableShift).
2. **Climate-driven regime change in credit models**: the drift literature treats macro shocks generically; nobody models *directional, slow-moving, spatially heterogeneous* climate drift (insurance repricing, EPC regulation, disaster frequency) as a distinct shift type with different detection/adaptation requirements. This is the natural bridge paper between the shift literature and sub-areas 3/6/8.
3. **OOD detection for tabular finance** is far behind vision/NLP; adversarial-validation is the folk method; principled tabular OOD scores evaluated on loan data are open.
4. **Performative prediction / feedback loops** (scores change behaviour, which changes data) — theory exists (Perdomo et al.), credit application empirically absent because it needs lender-side data; a simulation + public-data hybrid could still land.

### (c) Tractability
High: GSE data are *the* natural experiment archive; ENTSO-E/EIA for energy analogues; COVID forbearance visible in the performance files.

### (d) Crowded — avoid
Generic concept-drift detector comparisons on synthetic streams (a decade of ESWA papers); COVID-changed-everything descriptive papers (window closed).

---

## 6. LLMs / NLP in Credit and Climate Finance

### (a) Key recent papers

- **Sautner, van Lent, Vilkov & Zhang (2023), Journal of Finance** — firm-level climate exposure from earnings calls (ML keyword discovery); the measure now standard; negatively/positively linked to CDS spreads post-Paris; predicts cash-flow volatility.
- **Bingler, Kraus, Leippold et al. — ClimateBERT strand (FRL 2022 →)** — TCFD support is largely cheap talk; firms cherry-pick non-material disclosure.
- **"Judging It, Washing It: scoring and greenwashing corporate climate disclosures using LLMs" (arXiv 2502.15094, 2025)** — LLMs as disclosure scorers and greenwashing detectors.
- **Ge et al. (2025), British Journal of Management** — abnormal temperatures, climate disclosure, and syndicated loan pricing across 35 countries; voluntary call disclosure *mitigates* spread impact.
- **"The information content of managers' climate risk disclosure: evidence from conference calls" (J. Accounting & Public Policy, 2025)**.
- **FinBen (NeurIPS 2024 D&B)**; **Open FinLLM Leaderboard (2025)** — credit scoring included as an LLM task; imbalanced tabular tasks remain hard for LLMs.
- **"Generalist credit scoring through LLMs" (arXiv 2310.00566)** and **"Interpreting LLMs as credit risk classifiers" (arXiv 2510.25701, 2025)** — LLMs vs classical ML on tabular credit: competitive only in low-data regimes; explanation alignment weak.
- **"Foundation models for credit risk prediction: a game changer?" (arXiv 2605.18147, 2026)** — five tabular foundation models (TabPFN/TabICL family) on large credit datasets: **context-window construction explains more AUC variance than model family** — in-context learning as a new design axis.

### (b) Unresolved gaps and why they persist

1. **Text-derived climate signals have been linked to *pricing* (spreads, returns) but barely to *realised default/downgrade outcomes*.** The Sautner-measure ecosystem stops at market prices. Linking LLM-extracted transition/physical exposure to subsequent rating transitions, distress and bankruptcy (public: EDGAR filings + ratings actions + LoPucki bankruptcies) is open and squarely credit-risk. Persists because it needs long outcome windows and careful identification — feasible now that the measures exist back to ~2002.
2. **ISSB/CSRD-era disclosures are new text.** IFRS S2 reporting started 2024–25; nobody has yet built validated LLM pipelines for the *mandatory* disclosure regime (vs the voluntary TCFD era) or measured the cheap-talk-to-substance shift at the regime boundary — a clean natural experiment expiring soon (first-mover window ~2026–27).
3. **Measurement uncertainty of LLM-derived variables**: finance papers treat LLM labels as data; no standard for annotation uncertainty, prompt sensitivity, model-version drift, or hallucination auditing when the labels feed credit models. A methods paper ("econometrics of LLM-generated regressors" applied to climate-credit) would travel far. (Connects to sub-area 4: conformal prediction for LLM annotations exists in NLP, unapplied here.)
4. **Tabular foundation models for credit**: the 2026 arXiv result opens follow-ups — context-construction strategies, drift robustness of ICL, calibration/fairness of TFMs — all testable on public data.

### (c) Tractability
Good: SEC EDGAR (10-Ks, free), earnings-call transcripts (partially paywalled — a real constraint; workaround: EDGAR-only or Motley Fool/public transcript subsets), open-weight LLMs for reproducibility. Ratings histories partially public (issuer press releases, FISD is not free) — design around it.

### (d) Crowded — avoid
"ChatGPT reads 10-Ks and predicts returns" (2023–24 wave, now heavily mined); another dictionary-vs-BERT climate word-count measure; LLM sentiment on earnings calls generally.

---

## 7. Graph ML / Networks for Credit Contagion and Supply-Chain Climate Risk

### (a) Key recent papers

- **"Credit risk analysis for SMEs using GNNs in supply chain" (arXiv 2507.07854; ICBDAIDE 2025)** — SME default via transaction-network GNNs.
- **DH-GAT (2025)** — dynamic heterogeneous graph attention on ERP transaction streams; AUC 0.93 for 30-day contagion prediction.
- **"Forecasting credit default risk with graph attention networks" (Electronic Commerce Research & Applications, 2023/24)**.
- **"Supply chain financial risk assessment: a modified graph attention network" (Finance Research Letters, 2025)**.
- **Corporate default GNNs over heterogeneous firm networks** (supply links, ownership, board overlap; R-GCN variants, 2025).
- Adjacent economics: core-firm guarantees reduce related-SME PD ~23% (2025 strand); Basel Pillar-2 contagion-quantification framing.

### (b) Unresolved gaps and why they persist

1. **The reproducibility crisis is the defining feature**: nearly all GNN-credit papers use proprietary bank/platform/ERP data — results are unfalsifiable and un-buildable-upon. Persists because firm-to-firm network data (FactSet Revere, Bloomberg SPLC) is expensive and confidential. **The gap that is actually publishable with public data: constructing the network itself from public text** — SEC customer-concentration disclosures (Reg S-K Item 101), 10-K relationship extraction with LLMs (connecting sub-area 6), plus sectoral input-output tables — then propagating *climate* transition/physical shocks through it to firm credit outcomes. Climate-shock propagation through supply networks into credit risk is barely modelled anywhere.
2. **Uncertainty and evaluation for graph contagion models**: no coverage guarantees, no OOT evaluation standards, cherry-picked AUCs.
3. **Interbank/sovereign contagion GNNs** — older network-economics literature (DebtRank etc.) hasn't been rebuilt with modern GNN + public EBA stress-test/Pillar-3 disclosures.

### (c) Tractability
Medium — the binding constraint is network data. Viable public routes: Compustat/EDGAR customer-segment disclosures (free via EDGAR full-text), OECD/WIOD input-output tables, patent/ownership graphs (free), UK Companies House ownership network (fully open, underused). Firm default labels: bankruptcies (public dockets, LoPucki) are sparse — expect event-study or distress-proxy designs.

### (d) Crowded — avoid
GNN-on-proprietary-transaction-data papers (unreproducible, referees at Q1 econ/OR journals increasingly hostile); node-classification benchmarks on Elliptic/Bitcoin fraud graphs.

---

## 8. Time-Series / Forecasting ML for Energy Markets Where It Touches Credit

### (a) Key recent papers

- **Electricity price forecasting (EPF) core, 2024–26**: ENTSO-E-based adaptive ML for day-ahead prices in high-renewables zones (Energies, 2025); **"Electricity price forecasting: bridging linear models, neural networks and online learning" (arXiv 2601.02856, 2026)**; **"Predicting DART spread spikes in ISO electricity markets" (arXiv 2601.05085, 2026)**; **conformal EPF (arXiv 2502.04935, 2025)**; spike-occurrence classification (Forecasting, 2024). The Lago/Weron benchmarking discipline keeps this field unusually rigorous.
- **"Renewing Reliability: valuation and credit risk adjustments for renewable PPAs" (arXiv 2607.04781, 2026)** — first full CVA/DVA framework for wind PPAs with joint price-volume dynamics; explicitly notes PPA counterparty credit risk is "a dimension yet to be explored."
- **Energy Economics (2026)** — government-backed credit guarantees for offtaker counterparty risk under corporate PPAs.
- **Dallas Fed (2026)** — shift from utility to corporate PPA offtakers raises counterparty and merchant tail risk for project lenders.
- **"Machine learning-based price forecasting and risk management in renewable energy markets" (Sustainable Energy Research, 2025)**.
- **Sun et al. (2024), Business Strategy & the Environment** — climate transition risk raises enterprise default probability (Chinese listed firms); **Le Guenedal et al. (2025), Mathematical Finance** — corporate debt under transition-scenario uncertainty; **carbon price and credit portfolio loss with stochastic collateral (Quantitative Finance, 2025)**.

### (b) Unresolved gaps and why they persist

1. **The price-spike → counterparty-distress channel is unmodelled with ML.** The 2021 Texas Uri event (Griddy et al.) and the 2021–22 UK retail-supplier collapse (~30 failures) are documented case studies, but no one has built *predictive* early-warning models linking public market data (spike frequency, hedge-proxy exposure, spark spreads) to supplier/utility distress. Persists because it spans two communities (EPF engineers; credit economists) that don't co-author. Public data exists on both sides: ERCOT/ENTSO-E/Elexon prices; Ofgem supplier failures; utility financials via EDGAR/Companies House. Small-N default events → design as distress/downgrade prediction or survival analysis, not rare-event classification.
2. **Probabilistic EPF outputs are not consumed by credit models.** EPF now produces calibrated densities and conformal intervals, yet counterparty exposure models still use point forecasts or GBM assumptions. A pipeline paper (probabilistic EPF → EE/PFE → CVA for PPAs, all public data) bridges IJF/Energy Economics and Quantitative Finance audiences.
3. **Utility/genco default risk under transition scenarios with ML**: structural models exist (Le Guenedal); reduced-form ML with public fundamentals + NGFS scenarios is open.
4. **Negative prices / cannibalisation → project-finance debt service**: revenue-risk ML for merchant renewables touching lender metrics (DSCR forecasting) — thin literature, industry-relevant.

### (c) Tractability
High on the energy side (ENTSO-E transparency platform, EIA, ISO/RTO data, Ofgem registers all free); medium on the credit side (default events sparse; use downgrades, distress indicators, failures registers).

### (d) Crowded — avoid
Yet-another day-ahead EPF accuracy paper (the Weron school has industrialised this; entry bar very high without a new angle — the *credit consumption* of forecasts IS the new angle); LSTM-vs-XGBoost load forecasting.

---

## 9. Synthetic Data, Privacy, and the Benchmarking Problem

### (a) Key recent papers

- **"Synthetic tabular data generation: a comparative survey" (arXiv 2507.11590, 2025)** — modern generator taxonomy (GAN, VAE, diffusion, AR transformers) with finance-aware benchmarking.
- **"The elusive pursuit of reproducing PATE-GAN: benchmarking, auditing, debugging" (arXiv 2406.13985, TMLR 2024/25)** — flagship DP-synthetic results don't reproduce; a warning shot for the whole field.
- **"Risk in context: benchmarking privacy leakage of foundation models in synthetic tabular generation" (arXiv 2507.17066, 2025)** — DCR-style privacy metrics are inadequate; membership-inference auditing needed.
- **"Synthetic tabular generators fail to preserve behavioral fraud patterns" (arXiv 2604.13125, 2026)** — temporal/velocity/multi-account signals destroyed by current generators; directly analogous problems for credit performance data.
- **TabularARGN privacy-preserving generation (2025)**; hierarchical hybrid generation (arXiv 2605.28198, 2026).
- Context: MDPI/JRFM systematic reviews (2025–26) repeatedly note credit research concentrates on a handful of stale public datasets (German Credit is the 3rd-most-used dataset in *all* algorithmic-fairness research).

### (b) Unresolved gaps and why they persist

1. **No credit-risk-specific synthetic benchmark with temporal + macro structure.** Generators are evaluated on marginal fidelity and downstream AUC; credit needs *panel* structure (loan seasoning curves, vintage effects, macro co-movement, competing-risk outcomes) — exactly what the fraud-pattern paper shows generators destroy. Building "SynthCredit": (i) fit generators to GSE data, (ii) test whether synthetic data preserves survival curves, calibration, fairness metrics, and stress-test loss distributions, (iii) publish the evaluation suite. Persists because it requires credit-domain metrics that ML generator papers don't know about. Q1 fit: ESWA/EJOR + a datasets track.
2. **The "no good public dataset" problem as a research object**: a rigorous meta-study quantifying dataset concentration, temporal staleness, leakage folklore (e.g., LendingClub's post-hoc fields), and result fragility across the credit-ML literature — the credit analogue of the "COMPAS is broken" papers. High citation potential; needs systematic-review discipline.
3. **Privacy-utility-fairness triangle for credit synthetic data**: DP noise hits minority subgroups hardest — documented in census contexts, unquantified for credit fairness metrics.
4. **Regulatory acceptability of synthetic data for model validation** (EBA/ECB have no stated position) — a policy-methods hybrid paper.

### (c) Tractability
High: generators are open-source; GSE data as ground truth; compute moderate.

### (d) Crowded — avoid
Proposing yet another GAN variant (diffusion/AR-transformer papers appear weekly); DCR-only privacy evaluation (now considered inadequate).

---

## Cross-Cutting Synthesis: Where the Programme Should Aim

Three structural observations from this review:

1. **The methods-transfer arbitrage.** The highest-value gaps are systematically at *transfer* points: conformal prediction (mature in ML, absent in credit), dynamic survival ML (mature in biostatistics, thin in credit), probabilistic forecasting (mature in EPF, unconsumed by counterparty risk), LLM measurement theory (emerging in NLP, absent in credit econometrics). These suit a PhD-by-publication because each transfer is one self-contained paper.
2. **The energy × credit seam is genuinely underpopulated.** EPC-based lending fairness, price-spike-to-default channels, PPA counterparty ML, climate-drift-aware credit models — each sits between communities and has public data. This is where the candidate's industry background is a differentiator rather than a nice-to-have.
3. **Public-data credibility is rising, not falling.** Referee hostility to proprietary-data GNN/credit papers and to stale Kaggle benchmarks means public, reproducible designs (GSE, HMDA, EDGAR, ENTSO-E, EPC register, Ofgem) are increasingly an *advantage* at Q1 venues, provided the question is structural rather than "which classifier wins."

### Public dataset inventory (verified live, 2026)

| Dataset | Content | Best-suited sub-areas |
|---|---|---|
| Freddie Mac SF Loan-Level (~55M loans, 1999–2025Q3, actual losses) | PD/LGD, survival, drift, spatial | 2, 4, 5, 9 |
| Fannie Mae SF Performance | as above | 2, 4, 5 |
| HMDA (race/ethnicity/sex, pricing, denials) | fairness | 3 |
| SEC EDGAR (10-K/10-Q full text, XBRL) | LLM measures, networks | 6, 7 |
| Earnings-call transcripts (partial public) | climate exposure | 6 |
| ENTSO-E / EIA / ERCOT / Elexon | prices, spikes | 8 |
| UK EPC open register + Ofgem supplier registers | green lending, supplier failures | 3, 8 |
| Companies House (UK, incl. ownership) | networks, SME distress | 7, 8 |
| UCLA-LoPucki BRD, court dockets | corporate default labels | 6, 7 |
| DOE LEAD / FEMA NRI / First Street (partial) | climate-physical overlays | 3, 5 |

### Confirmed dead zones (do not enter)

- Classifier horse-races on LendingClub / German Credit / Give-Me-Some-Credit (LendingClub data frozen ~2020; referees flag it).
- SHAP-plots-as-contribution papers.
- Generic drift-detector or fairness-mitigator comparisons on synthetic/toy data.
- Day-ahead EPF accuracy increments without a downstream decision link.
- New GAN variants for tabular data.
- GNN credit papers on data nobody else can access.

---

*Compiled from live searches of arXiv (cs.LG, q-fin, stat.ME), SSRN, ScienceDirect (EJOR, ESWA, JBF, Energy Economics), Wiley (JF, Mathematical Finance, BJM), Springer, EBA/ECB/BIS/FSB/CFPB/Dallas Fed publications, July 2026. Author-year details verified where sources permitted; arXiv IDs given for preprints so claims can be re-checked before citing in submissions.*
