# UK-First Portfolio — 15 Q1-Target Papers

**Prepared:** 15 July 2026 · Governs execution order; the [original 18-proposal document](RESEARCH-PROPOSALS.md) remains the international extension bench (Phase 3).
**Standard:** every paper below carries a named gap, research questions, a public-data approach with identification, and a Q1 journal ladder — same bar as the main document.

---

## 1. Why UK-first

1. **The data moat is strongest at home.** The UK has arguably the world's best *open* registers for this agenda: address-level EPCs (~29M), the only G7-scale open corporate accounts set (Companies House iXBRL, including private SMEs), postcode-sector lending data (UK Finance), event-dated insolvencies (The Gazette API, Insolvency Service), Ofgem retail-distress data, half-hourly system data (Elexon/NESO), and open CfD contract/payment data (LCCC). US GSE data is public but *everyone* uses it; the UK joins are largely unbuilt.
2. **A dense natural-experiment calendar (§3)** gives UK papers identification that public US data often can't match.
3. **Institutional alignment:** UK PhD-by-publication enrolment, ABS/AJG-governed journal norms, and Bank of England/FCA/Ofgem policy engagement.
4. **First-mover windows are open in the UK specifically** — no incumbent papers on the flagship linkages below, while equivalent US spaces crowd fastest.

**Unchanged:** the three thesis pillars (P1 climate/transition→credit · P2 methods · P3 distributional/policy), the Q1 bar, public-data-only.

## 2. The UK data moat (additions to the [main inventory](../02-datasets/public-datasets-inventory.md))

| Dataset | Access | What it adds |
|---|---|---|
| UK Finance postcode-sector lending (mortgage stock, SME, personal) | Open | The missing UK credit-flow geography |
| MoJ Mortgage & Landlord Possession Statistics | Open, quarterly | County-court-level repossession outcomes |
| The Gazette insolvency notices (+ API); Insolvency Service statistics (by SIC industry, region) | Open | Event-dated firm & individual insolvency outcomes |
| **LCCC Data Portal** (CfD register, actual generation & payments, capture prices) | Open (CSV/JSON/API, weekly) | Renewables revenue-risk × credit designs |
| REPD (Renewable Energy Planning Database) | Open | Project locations/technologies/status |
| Payment practices reporting (gov.uk) | Open | Trade-credit distress signal |
| DESNZ postcode-level electricity & gas consumption | Open, annual | Realized energy use vs EPC ratings |
| ECO / Boiler Upgrade Scheme delivery statistics | Open, sub-regional | Retrofit-subsidy treatment variation |
| English IMD (+ Welsh/Scottish equivalents) | Open, LSOA | Deprivation dimension for fairness designs |
| Environment Agency open flood data (RoFRS, historic flood outlines) | Open | Property/area flood exposure |
| Land Registry Price Paid (incl. new-build flag) | Open | Transactions; Flood Re cut-off design |
| BBLS/CBILS scheme performance data | Open (lender-level only) | Pandemic loan defaults — supplement only |
| VOA non-domestic rating lists | Open | Business-premises characteristics for EPC matching |
| Scottish EPC register | Open (separate) | Extends EPC designs to Scotland |

**Dataset correction for the UK pivot:** the UK left EU-SILC after Brexit (last usable waves ~2018) — UK household designs run on **Understanding Society + Ofgem + DESNZ**; the EU-SILC 30-country panel becomes a Phase 3 companion.

## 3. UK natural-experiment calendar

| Shock | Date(s) | Used by |
|---|---|---|
| Flood Re launch; **pre-2009-build eligibility cut-off**; 2039 scheduled exit | Apr 2016 → | UK-5, UK-9 |
| MEES: domestic F/G letting bans | Apr 2018 / Apr 2020 | UK-4 |
| MEES: non-domestic F/G bans | Apr 2018 / Apr 2023 | UK-1, UK-4 |
| **Mandatory TCFD, staggered**: premium-listed FY ≥ Jan 2021; standard-listed FY ≥ Jan 2022; large private cos/LLPs FY ≥ Apr 2022 | 2021–22 | UK-6 |
| Retail supplier collapse (~30 failures) + SoLR levies | 2021–22 | UK-2, UK-8 |
| Energy price crisis; cap resets; Energy Price Guarantee | 2021–23 | UK-1, UK-3, UK-8 |
| Forced prepayment-meter moratorium | Feb 2023 | UK-3 |
| ECO3→ECO4 scheme waves; Green Homes Grant (2020–21) | 2018– | UK-11 |
| Named storms (Desmond, Ciara/Dennis, Babet, Henk…) | recurring | UK-9 |
| **EPC C by Oct 2030 rental mandate** (govt response Jan 2026; legislation targeted 2027; £10k cap) | now → 2030 | UK-4, UK-12 |

## 4. Portfolio at a glance — 15 papers

| # | Short title | Pillar | Phase | Primary target |
|---|---|---|---|---|
| **UK-1a** | **Address matching inverts effects in firm panels** | P1/P2 | **1** | **Energy Economics** |
| **UK-1b** | **Premises efficiency → firm survival** | P1 | **3 (2027–28)** | **Energy Economics** |
| UK-2 | Supplier-failure early warning | P1/P2 | 1 | Energy Economics |
| UK-3 | Fuel poverty → household arrears | P3 | 1 | Ecological Economics |
| ~~UK-4~~ | ~~Green redlining: MEES & the 2030 mandate~~ **WITHDRAWN** — all three designs fail pre-trends (A12) | P3 | — | — |
| UK-5 | Flood Re discontinuity → mortgage credit | P1 | **blocked-by-design (A14)** | J. Financial Stability |
| UK-6 | Mandatory TCFD → credit outcomes | P1 | 2 | IRFA |
| UK-7 | Renewables SPV credit: CfD & cannibalisation | P1 | 2 | Energy Economics |
| UK-8 | Backtesting scenarios with the UK energy crisis | P1 | 2 | J. Financial Stability |
| UK-9 | Storms, floods, and small-firm survival | P1 | 2 | J. Financial Stability |
| UK-10 | "BritCredit": open UK SME default benchmark | P2 | 2 | EJOR |
| UK-11 | Retrofit subsidies & household resilience | P3 | 2 | Ecological Economics |
| UK-12 | The EPC performance gap & green credit risk | P3/P1 | 2 | Energy Economics |
| UK-M1 | Conformal prediction for credit (PRA SS1/23 framing) | P2 | parallel | EJOR |
| UK-M2 | CreditShift regime benchmark | P2 | parallel | IJF |
| UK-M3 | Regulator-aligned XAI battery (FCA/PRA + EBA/ECB) | P2 | parallel | EJOR |

---

## 5. Phase 1 — start now (months 0–15)

### UK-1a. Address Matching Inverts Effects in Firm-Level Administrative Panels *(flagship, publishable now)*

> **Split from the original UK-1 on 16 July 2026, after the pipeline ran on the full register.**
> The planned question ("do firms in low-rated premises fail more?") is **not identifiable from
> data that exists today** — `dissolution_date` is populated for **0 of 5,734,779** Companies
> House rows, because the register removes dissolved firms rather than flagging them, so any
> address-matched panel is conditioned on survival. That question moves to **UK-1b**. The
> artefact discovered while trying to answer it is a stronger, immediately publishable paper.

**The finding.** Joining 1.3M non-domestic EPC certificates to 5.7M Companies House records on
address and regressing insolvency on premises efficiency yields a clean, significant,
**wrong-signed** result. With a registered-office concentration filter (≤5 firms/address) the
gradient is monotone (band A **0.53** → F **2.04**); the **identical model without it inverts**
(A **2.62** → F **0.63**), at **p < 1e-77**. Any study joining a firm register to premises data
on address, without measuring concentration, recovers this artefact and reports it as a real
effect. It generalises beyond energy to every administrative join of this shape.

**Why.** Companies House records the *registered office* — usually an accountant's address, not
the premises. 5,633,517 companies over 2,732,427 addresses; **max 75,522 at one address**. The
mechanism is an asymmetry: **81.36% of addresses host one company, but only 39.46% of companies
sit at such an address.** And matching selects *for* agents: the median matched firm sits at an
address shared with **52** companies (register median: 2).

**Supporting measurement findings:** `CareOf` is useless as an agent flag (0.45% populated; 1 of
the 75,522 at Shelton Street); string concentration understates (postcode max 88,424);
postcode+number matching rejected on evidence (81.88% of pairs name different floors).

**Estimand, stated:** 150,018 firms (n = 148,594). Composition shifts hard against the register
(Accommodation & food 5.48%→20.29%; Professional/scientific 11.74%→5.36%) — these are shops, pubs
and restaurants: owner-occupied, premises-based small firms, **not UK companies**.

**Ladder:** Energy Economics → Journal of Business & Economic Statistics → Data & Policy
(short-form fallback: Economics Letters).

### UK-1b. Premises Energy Efficiency and Firm Survival *(blocked by design; earliest 2027–28)*

**The original question, unchanged and still worth answering:** conditional on sector, size, age
and region, do firms operating from energy-inefficient premises fail at higher rates?

**Why it is blocked, precisely.** Not access — *existence*. Companies House publishes the register
as it stands today and removes dissolved companies, so both the risk set and the events in any
address-matched panel are selected on the outcome (winding-up notices link at 79.51%, CVLs at
31.52%, non-randomly). No reweighting fixes a risk set that excludes every firm that already
failed, and no archive or FOI recovers a register state never published.

**The unblock, already running.** A survival panel accrues **forward only**: a company present in
month *t* and absent in *t+1* dissolved in between. Monthly snapshot capture **started 2026-07**
(5,734,779 companies); first events available 2026-08; usable at ~12 months (2027-07), preferred at
24 (2028). Tooling: `_shared-infrastructure/code/ch_snapshot.py`; see
`docs/SNAPSHOT-CAPTURE.md`. **Every month without a snapshot is a month this paper can never have.**

**Inherits from UK-1a** (do not rebuild): the concentration filter and the evidence for it, the
matching pipeline, the characterised estimand, and the measurement findings. UK-1a is UK-1b's
methods citation — the compounding the programme was designed for: one infrastructure, two papers,
the second impossible without the first.

**Permanently lost:** the 2021–22 energy-shock DiD (the Gazette window opens 2022-01; the shock
began 2021 Q4 — no pre-period exists anywhere).

**Highest-value acquisition for both:** the **VOA rating list**, which would let matches be *scored*
rather than bounded.

**Ladder:** Energy Economics → Journal of Financial Stability → Business Strategy & the Environment.

### UK-2. Energy-Supplier Failure Early Warning *(= Proposal #9, GB-native)*

**Working title:** *"When the Spark Spread Kills: Predicting Energy-Supplier Failure from Public Market Data"*
**Gap:** the ~30 GB supplier failures of 2021–22 exist only as case studies; no predictive early-warning literature links public market data to supplier distress — price forecasters and credit economists don't co-author.
**RQs:** (1) Do spike exposure, hedge-position proxies (spark spreads, cap-vs-wholesale squeeze from published cap methodology), and customer-book composition predict failure hazard? (2) How far ahead was the 2021–22 cohort predictable? (3) What do calibrated failure probabilities imply for SoLR mutualisation and prudential retail regulation?
**Approach:** survival analysis on the census of licensed suppliers (Ofgem register) 2015–2025; Elexon settlement features; supplier accounts via Companies House; ERCOT/Uri replication; conformal predictive intervals (reuses UK-M1 machinery).
**Ladder:** Energy Economics → International Journal of Forecasting → IRFA.

### UK-3. Fuel Poverty and the Hierarchy of Household Arrears

**Working title:** *"Heat or Repay: Energy Distress and Household Arrears in Britain"*
**Gap:** energy-poverty and household-finance literatures don't communicate; GB utility arrears (record £3.85bn) are unmodelled "shadow debt" preceding formal credit distress.
**RQs:** (1) Does energy-arrears entry predict housing-arrears transitions? (2) Did price-cap resets and the Energy Price Guarantee shift the arrears hierarchy — which bills get sacrificed first? (3) Did the Feb-2023 prepayment-meter moratorium substitute disconnection risk into debt accumulation?
**Approach:** **Understanding Society** panel (arrears items, energy burden) linked at LSOA to DESNZ fuel poverty; Ofgem supplier-level debt/PPM series; MoJ possessions as the severe-outcome margin; cap-reset timing as high-frequency identification.
**Ladder:** Ecological Economics → Energy Economics → Energy Policy.

### UK-4. Green Redlining: MEES, the 2030 Mandate, and the Geography of Mortgage Credit

**Working title:** *"Priced Out by the Meter: Energy-Efficiency Mandates and the Allocation of Mortgage Credit in England and Wales"*
**Gap:** as underwriting absorbs EPC criteria, low-EPC housing — concentrated in deprived areas — faces an unquantified credit-access channel. The **EPC-C-by-2030 government response (Jan 2026)** makes announcement effects identifiable *now*.
**RQs:** (1) Did MEES F/G bans reduce credit flow and values in F/G-heavy areas, and who bears it (IMD gradient)? (2) Are 2030-mandate announcement effects visible in buy-to-let vs owner-occupier lending? (3) Do lender EPC policies generate deprivation-correlated disparities?
**Approach:** UK Finance postcode-sector lending × EPC stock composition × IMD; Land Registry and MoJ possessions as outcomes; MEES diff-in-diff by F/G stock share; Jan-2026 event study by D-and-below share; hand-collected lender criteria layer.
**Ladder:** Energy Economics → JBF → Ecological Economics. Fast announcement-effect result → **Finance Research Letters** (first output of the programme).

### UK-5. Insured by Birthday: The Flood Re Cut-off and the Credit Consequences of Insurability

**Gap:** UK evidence stops at prices and repricing failures (Garbarino & Guin JFI 2021; Garbarino et al. J. Risk & Insurance 2024; 2025–26 "climate prisoners" work on values/mobility). The **credit channel — lending volumes, terms, arrears, possessions — is open**, and Flood Re's design gifts identification: homes **built from 1 Jan 2009 are permanently ineligible**, so otherwise-similar flood-zone properties face different insurance regimes, diverging as the 2039 exit approaches.
**RQs:** (1) Does the 2009-build cut-off shift lending and transaction financing in flood zones (discontinuity in build-year × flood exposure)? (2) Do flood events produce worse arrears/possession outcomes in ineligible stock? (3) Are 2039-exit anticipation effects detectable as the horizon shortens?
**Approach:** EA flood data × Land Registry (new-build flag; build dates via EPC) × UK Finance postcode lending × MoJ possessions; RDD around the build-year boundary within flood-risk bands; named-storm event studies × eligibility.
**Ladder:** Journal of Financial Stability → JBF → Energy Economics (JEEM long-shot — the design is clean enough to try).

## 6. Phase 2 — core pipeline (months 9–30)

### UK-6. Does Mandatory Climate Disclosure Move Credit? The UK's Staggered TCFD Experiment

**Gap:** the disclosure→debt literature is pricing-focused and dominated by China A-share and lender-side designs; the UK ran the world's first *mandatory* TCFD regime with a **staggered rollout** (premium-listed FY ≥ Jan 2021; standard-listed 2022; large *private* companies/LLPs FY ≥ Apr 2022) — and its effects on **real credit outcomes** (rating actions, insolvency, distress), especially for the never-before-treated private-company tier, are unstudied.
**RQs:** (1) Did mandated disclosure shift credit outcomes and rating actions, using rollout staggering for identification? (2) Did *private* large companies — no market price channel — show different real effects than listed firms? (3) Did disclosure content (LLM-scored specificity vs boilerplate) predict subsequent distress, and did the mandate change informativeness (cheap-talk boundary test)?
**Approach:** annual-report text via Companies House bulk + FCA NSM; open-weight LLM scoring with measurement-uncertainty reporting; outcomes from Gazette insolvencies, 17g-7 rating actions (UK issuers), payment-practices deterioration; staggered diff-in-diff with size-threshold discontinuities (the regs' 500-employee/£500m tests).
**Ladder:** IRFA → JBF → BSE. **Why it wins:** the private-firm arm exists nowhere else in the world — only UK data can answer it.

### UK-7. Cannibalisation and Credit: Revenue Risk in the UK Renewables Fleet

**Gap:** PPA/merchant revenue risk is flagged as unexplored for counterparty credit (2026 arXiv CVA work), and **UK project SPVs file public accounts** — an unexploited census of renewable-project leverage and distress. LCCC publishes contract-level CfD generation, payments, and capture prices openly.
**RQs:** (1) How has capture-price cannibalisation and negative-price exposure shifted revenue adequacy across the fleet (CfD vs merchant vs ROC vintages)? (2) Do SPV accounts show corresponding balance-sheet stress (leverage, impairments, going-concern language, refinancing)? (3) What does the CfD regime's revenue floor imply for project-debt risk pricing as AR4+ negative-price rules bind?
**Approach:** LCCC portal (contract terms, actual payments, capture prices) × Elexon prices (negative-price hours) × REPD (technology/location) × Companies House SPV accounts matched by name/address/PSC; panel of ~thousands of project companies; distress-margin outcomes.
**Ladder:** Energy Economics → Energy Policy → Quantitative Finance (CVA variant).

### UK-8. The First Backtest, UK Edition: Did Climate Scenarios Predict the Energy Crisis's Credit Toll?

**Gap:** climate stress tests are never validated; the 2021–23 crisis is a realized disorderly-transition mini-scenario. The Bank of England's **CBES (2022)** published sectoral loss projections that have never been confronted with outcomes.
**RQs:** (1) Did realized sectoral insolvencies (Insolvency Service by SIC) and downgrades match CBES/NGFS disorderly-scenario orderings and magnitudes? (2) Where predictions failed, was it the price path, pass-through, or the credit mapping? (3) What does this imply for CBES's successor exercises?
**Approach:** map CBES/NGFS sectoral stress to testable predictions; Insolvency Service quarterly insolvencies by industry × energy intensity (ONS input-output); synthetic-control/event-study handling of fiscal support (EPG, business relief); companion error decomposition.
**Ladder:** Journal of Financial Stability → Energy Economics → Climate Policy.

### UK-9. Storms, Floods, and Small-Firm Survival

**Gap:** SME physical-climate-credit evidence is nearly absent outside a handful of EU papers, and **UK commercial property sits outside Flood Re** (residential-only) — an insurance-gap amplifier no one has studied. Both exposure (EA open flood data) and outcomes (Gazette/Companies House) are open and UK-complete.
**RQs:** (1) Do flood-zone firms show elevated insolvency hazard after named storms, and does the effect persist? (2) Is the commercial insurance gap visible — do effects concentrate where residential neighbours (Flood Re-protected) recover but businesses fail? (3) Do premises characteristics (VOA) and firm balance sheets (iXBRL) buffer or amplify?
**Approach:** georeferenced firm panel (Companies House × VOA × EA flood outlines); staggered event studies around named storms 2013–2026; survival models with flood-zone × storm interactions; UK-1's matching infrastructure reused.
**Ladder:** Journal of Financial Stability → BSE → Energy Economics.

### UK-10. BritCredit: An Open Benchmark for SME Default Prediction from National Registers

**Gap:** there is **no open, large-scale SME default benchmark anywhere** — credit ML papers recycle stale Kaggle sets, and the reproducibility critique is now referee-standard. The UK is the only G7 economy whose full company-accounts filing set (iXBRL) *and* event-dated insolvency record (Gazette) are both open — the ingredients for the first national-universe benchmark.
**RQs:** (1) What default-prediction performance is achievable from filed accounts alone across ~2M SMEs, with honest temporal splits? (2) How do minimum-tagging, filing lags, and micro-entity exemptions bound the information ceiling (a measurement paper inside a benchmark paper)? (3) Which model classes win under regime shift (pre/post energy crisis splits — the UK companion to CreditShift)?
**Approach:** build + document + release the cleaned panel (accounts → features; Gazette → labels; fixed splits; baseline zoo; licence-compliant build scripts). Position against German Credit/LendingClub staleness.
**Ladder:** EJOR → International Journal of Forecasting → Decision Support Systems. **Why it wins:** infrastructure the field then cites; feeds UK-1, UK-6, UK-9, UK-M1–M3.

### UK-11. Do Retrofits Pay Their Way? Energy-Efficiency Upgrades and Household Financial Resilience

**Gap:** the efficiency-arrears correlation (Guin–Korhonen, BoE) is correlational; no causal evidence links **retrofit subsidies** to credit outcomes anywhere. ECO scheme waves and eligibility rules (benefits-receipt × EPC D–G bands) create fuzzy discontinuities; delivery statistics are published sub-regionally, and retrofits are visible in the EPC register via certificate updates.
**RQs:** (1) Do subsidised retrofits causally reduce fuel-poverty persistence and payment distress? (2) Do effects survive the performance gap (modelled vs actual savings — links UK-12)? (3) What is the implied credit-risk case for green home-lending products?
**Approach:** ECO3/ECO4 wave timing and eligibility discontinuities; EPC certificate-update panel as treatment observation; outcomes from DESNZ fuel poverty (LSOA), Understanding Society, MoJ possessions; area-level and household-level designs triangulated.
**Ladder:** Ecological Economics → Energy Economics → Energy Policy.

### UK-12. Does the Label Lie? The EPC Performance Gap and the Pricing of Green Credit

**Gap:** green-mortgage advocacy (and the EBA/PRA "green supporting factor" debate) assumes EPC ratings proxy actual energy costs. The measured **performance gap** (rated vs realized consumption) is documented by building scientists but has never been carried into the credit argument: if labels mismeasure bills, the efficiency-default correlation may be selection, not cash flow.
**RQs:** (1) How large and socially patterned is the gap between EPC-modelled and DESNZ-measured postcode consumption? (2) Does the efficiency-arrears/possessions gradient survive replacing labels with realized consumption? (3) What do the answers imply for green-mortgage underwriting and prudential treatment?
**Approach:** EPC register (modelled kWh) × DESNZ postcode actual consumption × IMD; gap decomposition (dwelling vs behaviour); re-estimate distress gradients (MoJ possessions, fuel-poverty transitions) under both measures.
**Ladder:** Energy Economics → Energy Policy → Ecological Economics. **Why it wins:** flips a policy consensus with two open datasets nobody has joined.

## 7. Parallel methods track (data-agnostic; full specs in [main document](RESEARCH-PROPOSALS.md))

- **UK-M1 (= #3). Conformal prediction for credit under regime shift** — framed against **PRA SS1/23** and the BoE/FCA ML surveys alongside EBA/ECB; US GSE data (stated openly — the method is the contribution); UK-10 provides the UK replication testbed once built. *EJOR → IJF → DSS.*
- **UK-M2 (= #12). CreditShift benchmark** — regime-based splits across GFC/COVID/rate shock; UK-10 becomes its companion dataset paper. *IJF → EJOR (+ NeurIPS D&B for visibility).*
- **UK-M3 (= #17). Regulator-aligned XAI battery** — operationalising **FCA Consumer Duty + PRA SS1/23** *and* EBA/ECB expectations: a two-jurisdiction test battery is more novel than the EU-only original. *EJOR → DSS → IJF.*

## 8. Phase 3 — international bench (months 18+)

The strongest non-UK proposals ([#1 Climate-LGD, #2 SBA chronic hazards, #5 damage-function uncertainty (+ CBES angle), #6 EU scenario backtest, #7, #10, #13–#18](RESEARCH-PROPOSALS.md)) queue here unchanged, giving the thesis international scope once the UK moat is banked.

## 9. Revised starting sequence

| Months | Action |
|---|---|
| 0–3 | Build the two core pipelines: (a) EPC + Companies House + Gazette; (b) UK Finance lending + Land Registry + MoJ + EA flood. Ship UK-4's announcement event study → **Finance Research Letters**. |
| 3–12 | UK-1 (flagship) + UK-3 in parallel (two pillars covered); UK-M1 methods track begins. |
| 9–18 | UK-5 and UK-2; UK-10 dataset build (feeds everything); EU-SILC access application filed for Phase 3. |
| 15–30 | Three of {UK-6, UK-7, UK-8, UK-9, UK-11, UK-12} chosen by pipeline readiness and referee signals; UK-M2/M3 as methods bandwidth allows; #5 while the NGFS/CBES window stays hot. |

**Thesis narrative:** *"Energy transition, climate risk, and credit: evidence from the United Kingdom's open data infrastructure"* — any 3 of {UK-1, UK-3, UK-4, UK-5, UK-6} plus one methods paper forms an examinable, coherent portfolio; the remainder are upside.

---

*Key new-claim sources: GOV.UK PRS energy-performance government response (Jan 2026); FCA LR 9.8.6R and the Companies (Strategic Report) (Climate-related Financial Disclosure) Regulations 2022 (staggered TCFD rollout); LCCC Data Portal (dp.lowcarboncontracts.uk — CfD actuals, capture prices, open CSV/API); Garbarino & Guin (JFI 2021), Garbarino et al. (J. Risk & Insurance 2024); Flood Re eligibility rules (pre-2009 build; scheme end 2039); GOV.UK BBLS performance data (lender-level only).*
