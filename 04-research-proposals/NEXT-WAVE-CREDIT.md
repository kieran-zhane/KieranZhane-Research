# Next-Wave Credit Risk Proposals — CR-1 to CR-7

**Prepared:** 20 July 2026 · **Agent:** F5-Credit (deep-research pass, credit-risk sector)
**Scope:** consumer, mortgage, SME/corporate, and sovereign-adjacent credit risk — scoring, provisioning, model risk, regulation. UK-first, public data only, Q1 rigour.
**Relationship to existing documents:** extends [RESEARCH-PROPOSALS.md](RESEARCH-PROPOSALS.md) (19 proposals) and [UK-FIRST-PORTFOLIO.md](UK-FIRST-PORTFOLIO.md) (15 UK papers) with **seven new credit-native candidates**. Nothing below duplicates an existing proposal, and nothing resurrects the excluded list (no Kaggle/LendingClub horse-races, no DealScan/AnaCredit/Orbis dependencies, no ToS-grey scrapes).

---

## How this list was built

Every candidate passed four gates on 20 July 2026:

1. **Lead dataset verified live** — exact source, coverage window, and access status checked by web verification this day (log in §10). No candidate rests on the discontinued UK Finance postcode series (Section 6 learning) or on data whose licence is unconfirmed.
2. **Novelty scanned by topic AND data source** (the Section 3(b) discipline): for each candidate, the 1–3 nearest works are named and the delta stated. Where the nearest work is in law, public administration, or a commercial tracker rather than finance, that is itself the finding.
3. **Programme-learning compliance:** measurement-first framings preferred over fragile causal designs (Section 3 learnings); any survival design that needs a firm register respects the Companies House dissolved-firm constraint and the forward-accruing snapshot (usable ~2027); class-conditional evaluation on imbalanced outcomes (Section 3(l)) is built into every predictive candidate; free-but-registered sources are flagged as user-action dependencies up front.
4. **Q1 ladder named** per candidate. Journal of Credit Risk is deliberately avoided as a primary target (not Q1); it appears nowhere below.

**Infrastructure these candidates reuse:** the Gazette API pipeline (built for UK-10), the Companies House iXBRL parser (UK-10/UK-1), the conformal/class-conditional evaluation library (UK-M1), the CreditShift regime taxonomy (UK-M2), and the full Freddie SFLLD on disk.

### Portfolio at a glance

| # | Short title | Segment | Tier | ID risk | Primary target | Lead datasets (all verified public) |
|---|---|---|---|---|---|---|
| CR-1 | Arrears without possessions: the forbearance wedge | Mortgage | 1 | Low-mod | J. Financial Stability | MoJ possessions × FCA/BoE MLAR × Census 2021 |
| CR-2 | The price of a fresh start: DRO fee abolition | Consumer | 1 | Low | JBF | Insolvency Service monthly + LA-level stats |
| CR-3 | Who pulls the trigger: petitioning creditors | Corporate | 1 | Low-mod | J. Corporate Finance | Gazette WUP notices × Insolvency Service |
| CR-4 | Stage discretion in public view (IFRS 9) | Banks/provisioning | 1–2 | Moderate | J. Financial Stability | EBA transparency exercises 2016–2025 |
| CR-5 | Credit risk without a market: council distress | Sovereign-adjacent | 2 | Mod-high | J. Financial Stability | MHCLG outturn × PWLB × s114/EFS record |
| CR-6 | Stretching the chain: payment practices as distress signal | SME/trade credit | 2 | Moderate | JBF | Gov.uk payment-practices reports × Gazette |
| CR-7 | Complaints as early warning: FOS data and lender exit | Consumer/conduct | 2–3 | Mod-high | JBF | FOS + FCA firm-level complaints data |

---

## CR-1. Arrears Without Possessions: Forbearance Institutions and the Mortgage Distress Pipeline Across Three UK Rate Shocks

**Segment: mortgage credit · Tier 1 · Identification risk: low-moderate · Flagship candidate of this wave**

**Working title:** *"Arrears Without Possessions: How Forbearance Rewired the UK Mortgage Distress Pipeline, 1990–2026"*

**The gap.** The 2021–24 UK rate shock (Bank Rate 0.1% → 5.25%) produced the sharpest repayment-burden increase since 1990 — yet possessions stayed at roughly a quarter of their 1991 and 2009 levels while arrears balances climbed to £20bn+. The wedge between arrears and possessions is the institutional fingerprint of two decades of accumulated forbearance machinery: the 2008 Pre-Action Protocol, MCOB forbearance rules, the COVID possession moratorium, and the June 2023 Mortgage Charter. No academic paper measures this pipeline — entry (arrears bands), progression (claims, orders), and exit (possessions, sales) — across the three rate/recession episodes, or asks what the compressed possession margin means for loss-given-default and lender incentives (the UK counterpart of the US "foreclosure delay" literature, which has no UK analogue despite better public data). The programme's CARES-Act lesson (Section 6: forbearance creates measurement breaks that masquerade as low risk) is precisely the phenomenon, made the object of study rather than a nuisance.

**Research questions.**
- RQ1: How does the arrears→claim→order→possession transition funnel differ across 1990–92, 2008–10, and 2022–25, at matched arrears severity? Where in the funnel did each era's forbearance layer bind?
- RQ2: Did the Mortgage Charter (June 2023) measurably divert flows (claims deferred, term extensions, interest-only switches), and did the diverted stock re-emerge as later-stage arrears in 2024–26 MLAR bands?
- RQ3: What is the geography of the residual possession margin — do court-level claim rates load on the leverage of local housing markets (Census 2021 mortgaged-tenure share × price-to-income) or on court capacity/backlog?
- RQ4: What does a compressed possession margin imply for LGD and provisioning: does slower resolution trade lower possession counts for higher severity (bridge to Proposal #1's LGD machinery)?

**Verified data (all open, no registration).**
- **MoJ Mortgage and Landlord Possession Statistics** — quarterly, England & Wales, claims/orders/warrants/repossessions by county court and local authority; CSVs from 2003, national series to 1987 via Commons Library SN04769. gov.uk collection + data-visualisation CSVs. Verified 2026-07-20.
- **FCA/BoE MLAR (Mortgage Lenders and Administrators Return) statistics** — quarterly since 2007 Q1, long-run Excel tables: arrears balances by severity band, new arrears, new possessions, loan performance. Joint FCA/PRA publication, open. Verified 2026-07-20.
- **Census 2021 tenure (TS054)** at LSOA (mortgaged share); **Land Registry Price Paid** (open); **BoE Bankstats** effective rates on outstanding vs new mortgages (open). UK Finance national arrears/possessions press data usable as a cross-check only (citable facts; the *postcode* series stays excluded per programme ruling).

**Nearest neighbours + delta.**
1. **Aron & Muellbauer (2016), *Journal of Urban Economics* 94, 32–53** — aggregate UK arrears/possessions model, quarterly 1983–2014, double-trigger framework. *Delta: their sample ends before the rate shock; national aggregates only; no court-level geography; no forbearance-institution decomposition; no funnel/pipeline framing.*
2. **BoE Financial Stability Report analyses of mortgagor stress (2023–25)** and FCA Mortgage Charter monitoring — policy monitoring, not research; no episode comparison, no severity-matched funnel.
3. **US foreclosure-delay literature** (judicial vs non-judicial timelines and loss severity) — the mechanism template; *no UK counterpart exists on public data.*

**Method sketch.** Build the quarterly funnel matrix (arrears band × stage) 1990–2026 by splicing MLAR (2007→) with historical CML/Compendium series (1987→); severity-matched episode comparison (given X months' arrears, P(claim), P(order|claim), P(possession|order) per era); interrupted time-series around sharply dated institutions (Pre-Action Protocol Nov 2008, moratorium Mar 2020, Charter Jun 2023) with the claims/arrears ratio as outcome; court-level panel regressions of claim rates on Census leverage exposure and HMCTS backlog stats; MDE reported for every null (Section 3(f)). Measurement-first: the paper's product is the funnel itself, with the Charter ITS as the policy layer, not a structural causal claim.

**Ladder:** Journal of Financial Stability → JBF → International Journal of Forecasting (forecasting variant: possession-flow projection under rate paths). Housing-focused fallback: Journal of Housing Economics.

**Why it wins:** three decades of open administrative data nobody has assembled into one pipeline; the one-line finding ("Britain abolished repossession without legislating it") writes its own abstract; direct PRA/FCA policy relevance (forbearance loads risk into LGD, not PD — the parameter regulators are not watching).

---

## CR-2. The Price of a Fresh Start: Fee Abolition, Eligibility Cliffs, and the Industrial Organisation of Personal Insolvency

**Segment: consumer credit · Tier 1 · Identification risk: low (sharpest natural experiments in this wave)**

**Working title:** *"The Price of a Fresh Start: What a £90 Fee Reveals About the Demand for Debt Relief"*

**The gap.** On 6 April 2024 England & Wales abolished the £90 Debt Relief Order fee; DRO volumes jumped ~78% within weeks, and successive monthly records followed (45,917 DROs in the year, +41%). In June 2024 the debt ceiling rose from £30,000 to £50,000 and the vehicle exemption from £2,000 to £4,000; June 2021 had already widened criteria; February 2023 added DRO hubs; the FCA separately banned debt-packager referral fees (2023), rewiring the IVA acquisition funnel. This is a suite of sharp, dated, national policy discontinuities on a monthly-published outcome — and no economics paper exploits any of them. The US literature (liquidity constraints and bankruptcy filing) established that access costs gate debt relief; the UK just ran the clean experiment of setting the price to zero, with a substitution margin across three instruments (bankruptcy/DRO/IVA) the US does not have. The IVA side adds an untouched industrial-organisation layer: the Insolvency Service publishes **provider-level IVA registrations and termination/failure rates** — the "IVA factory" market structure is measurable from official statistics.

**Research questions.**
- RQ1: What is the fee elasticity of debt-relief take-up? Decompose the post-April-2024 surge into acceleration (timing), substitution (from bankruptcy/IVA/informal arrangement), and genuinely new relief (net entry).
- RQ2: Who was priced out? Use the annual local-authority-level insolvency data × IMD to test whether fee abolition disproportionately raised take-up in deprived areas (the distributional question the £90 fee posed by construction).
- RQ3: Does instrument mix respond to supply-side incentives — did the debt-packager referral ban and DRO reforms shift the DRO/IVA boundary, and do high-volume IVA providers show systematically worse termination outcomes (provider-level failure rates)?
- RQ4: What does the reform sequence imply for the "missing bankruptcies" question — is measured insolvency an outcome of distress or of the fee/eligibility menu (a measurement-validity result for every study that uses insolvency counts as a distress proxy, including this programme's own UK papers)?

**Verified data (all open).**
- **Insolvency Service Individual Insolvency Statistics** — monthly tables (each month since January 2022 in the current release; quarterly/annual series much longer), by instrument (bankruptcy, DRO, IVA). Verified 2026-07-20, including the April/May 2024 fee-abolition commentary and the reform-review release.
- **Individual Insolvencies by Location, Age and Gender** — annual, England & Wales, by local authority, ward, and parliamentary constituency, by age and gender. Verified 2026-07-20.
- **Individual Voluntary Arrangements: Outcomes and Providers** — annual official statistics with provider-level registrations and termination rates (2024 and 2025 editions verified live).
- **Breathing Space (Debt Respite Scheme) monthly statistics** — within the Insolvency Service official-statistics collection (confirm exact table granularity at G1). **English IMD** (open, LSOA).

**Nearest neighbours + delta.**
1. **Gross, Notowidigdo & Wang (2014), *Review of Economics and Statistics*** (liquidity constraints and consumer bankruptcy: tax-rebate evidence) — access costs gate filing. *Delta: they infer the fee margin from liquidity shocks; the UK abolished the fee outright — direct price variation, plus a multi-instrument substitution margin and provider-level supply side.*
2. **Spooner (2025), *Journal of Law and Society*** — "The local injustice of bankruptcy: geographical variation in access to debt relief in England." *Delta: law-journal, descriptive-geographic; no causal exploitation of the 2024 reforms, no elasticity, no provider IO, no credit-risk framing.*
3. **Insolvency Service post-implementation review (2025–26)** confirming reforms "widened access" — official evaluation, not identification. *Delta: event-time decomposition, distributional incidence, and substitution none of it attempts.*

**Method sketch.** Interrupted time-series / event-time analysis on monthly counts by instrument around the five dated reforms; synthetic-counterfactual from pre-period seasonal structure (and Scotland/NI as institutional comparators, different insolvency regimes — treat carefully); LA-level long-difference around April 2024 × IMD quintile; provider-level outcome analysis from the IVA publication; explicit acceleration-vs-net-entry bounding (the abstract-carrying statistic — stress-test it first against seasonality and the June 2024 ceiling change, per G2 discipline).

**Ladder:** JBF → Journal of Financial Stability → Fiscal Studies (policy variant). Short first result (the elasticity number) → Finance Research Letters.

**Why it wins:** the cleanest identification available anywhere in this programme (national policy, sharp dates, monthly public outcome, mechanical fee change); zero data risk; speaks to a live policy debate (personal insolvency framework review) and to the measurement validity of every insolvency-count-based study.

---

## CR-3. Who Pulls the Trigger? Petitioning Creditors and the State-Contingent Enforcement of Corporate Debt

**Segment: SME/corporate credit · Tier 1 · Identification risk: low-moderate · Cheapest marginal cost in this wave (reuses Gazette infrastructure)**

**Working title:** *"Who Pulls the Trigger? Creditor Identity and the Enforcement Cycle in UK Corporate Insolvency"*

**The gap.** Every winding-up petition against a UK company is advertised in The Gazette (notice code 2450) **with the petitioning creditor named**, alongside dismissals (2461) and subsequent orders — a public census of *who* forces firms into compulsory liquidation, when. Nobody has built it. The composition is known anecdotally to be dominated by HMRC and to swing violently with policy: CIGA 2020 suspended most petitions (June 2020, tapering to March 2022), then HMRC's post-COVID enforcement resumption drove compulsory liquidations to multi-decade highs in 2023–25. That makes measured corporate "default" partly a function of one creditor's enforcement stance — a state-contingent label problem directly analogous to the CARES-forbearance confound the programme documented on the SFLLD (Section 6), now on the corporate side, and a direct data-quality input to UK-10's BritCredit labels (Gazette-derived default labels inherit the enforcement cycle). The nearest UK finance work (Franks–Sussman) studied *bank-led* distress resolution from proprietary bank files twenty years ago; the public petition record has never been exploited.

**Research questions.**
- RQ1: What is the composition of petitioning creditors (HMRC, banks/asset-based lenders, trade creditors, landlords, employees) 2010s–2026, and how did it shift across the CIGA windows and the HMRC resumption?
- RQ2: Do creditor types enforce on different margins — firm size, age, sector, balance-sheet state (iXBRL join), and days-since-distress-signal (late filing, striking-off notices)? Is HMRC a "slow" enforcer that lets zombies accumulate, or an indiscriminate one?
- RQ3: How much of the 2022–25 compulsory-liquidation wave is enforcement catch-up versus new distress? Construct an enforcement-adjusted insolvency series (the counterfactual insolvency rate under constant petitioner behaviour).
- RQ4: What do petition→order conversion rates (petitions dismissed/withdrawn vs granted, visible in Gazette notice sequences) reveal about petitioning as a *collection device* rather than a liquidation device, by creditor type?

**Verified data.**
- **The Gazette** — notice types 2450/2451 (petitions to wind up, petitioner named in notice text), 2461 (dismissals), winding-up orders; structured-data API and data-reuse route verified live (thegazette.co.uk/data); archive coverage for companies/insolvency notices back to 1998, structured feeds thinner earlier. **G1 gate: quantify parseable petitioner-name coverage by year before committing the start date** — the programme's existing pull window opens 2022-01; the paper is viable on 2022–26 alone (the CIGA exit and HMRC resumption are inside it) and strengthens with every year of backfill. Verified 2026-07-20.
- **Insolvency Service company insolvency statistics** — monthly/quarterly compulsory liquidations, CVLs, administrations by industry (open) — the independent aggregate cross-check (external trackers confirm Gazette-derived counts reconcile to it).
- **Companies House iXBRL accounts + register** (existing infrastructure) for firm covariates; **HMRC annual reports** for enforcement-policy dating.

**Nearest neighbours + delta.**
1. **Franks & Sussman (2005), *Review of Finance*** — UK distressed SME resolution inside banks' rescue units, proprietary data, pre-2000. *Delta: public census, all creditor types, 2020s enforcement cycle; petition margin (pre-insolvency) not workout margin.*
2. **Commercial trackers (e.g. CompanyDebt's monthly Gazette WUP tracker)** — proves the data parses; counts only, no creditor-type analysis, no research design. *Delta: petitioner identity, firm covariates, policy windows.*
3. **CIGA 2020 post-implementation review / insolvency-law commentary** — documents the moratorium; no quantitative composition or counterfactual work. *Delta: the enforcement-adjusted insolvency series.*

**Method sketch.** Parse petitioner names from 2450 notices; classify by creditor type (HMRC exact-match; banks via FCA register; remainder trade/landlord via CH match of petitioner names — classification quality is itself a documented measurement contribution, per UK-1a's template); event studies around the dated CIGA thresholds and HMRC resumption; competing-risks at firm level (petition by type vs CVL vs strike-off) on the iXBRL-matched subsample; decomposition of the 2022–25 wave. Class-conditional metrics throughout (petitions are rare events).

**Ladder:** Journal of Corporate Finance → JBF → Journal of Financial Stability.

**Why it wins:** a first census on infrastructure already built (the Gazette pipeline exists for UK-10); the enforcement-cycle result reframes every study that uses UK insolvency as a distress outcome — including three of the programme's own papers, which can then cite it; genuine white space (the novelty scan finds law-practice guides and a commercial tracker, no academic incumbent).

---

## CR-4. Stage Discretion in Public View: IFRS 9 Staging Heterogeneity and Its Predictive Content in the EBA Transparency Panel

**Segment: bank provisioning / model risk · Tier 1–2 · Identification risk: moderate**

**Working title:** *"Same Shock, Different Stages: Provisioning Discretion and the Information Content of IFRS 9 Staging in Europe's Public Bank Data"*

**The gap.** The credible IFRS 9 evidence (Behn–Couaillier and successors) runs on AnaCredit — supervisory loan-level data unavailable to outside researchers, and on the programme's excluded list. But the **EBA transparency exercises** publish bank-by-bank IFRS 9 exposures *by stage* (performing/underperforming/non-performing with stage 1/2/3 splits, by country of counterparty and portfolio), semi-annual reference dates, ~119 banks, as clean CSVs with data dictionaries — a public panel spanning COVID (2020), the rate shock (2022–24), and the 2023 banking stress, that no published academic paper has used for the staging-discretion question. Two banks holding the same country-sector portfolio can report very different stage-2 shares; whether that dispersion is information (earlier recognition) or discretion (capital management), and whether stage-2 inflows *predict* subsequent stage-3/NPL migration bank-by-bank, is open on public data. The regulatory hook is live: procyclicality of ECL and the Basel output-floor interaction are on the EBA/BCBS agenda through 2027.

**Research questions.**
- RQ1: How dispersed is stage-2 classification conditional on portfolio composition (country × sector × asset class), and is dispersion stable within banks over time (a "staging style" fixed effect)?
- RQ2: Does a bank's stage-2 inflow predict its own subsequent stage-3/NPL formation 6–24 months ahead — is staging informative — and does predictive content vary with capital headroom (the discretion test on public data)?
- RQ3: Did staging behave asymmetrically across regimes: COVID (overlays, payment holidays), the 2022–24 rate shock, and the 2023 stress — and did banks that staged earlier suffer smaller subsequent loss surprises?
- RQ4: What does the dispersion imply for supervisory comparability — how much of the cross-bank coverage-ratio variation is portfolio vs style (a variance decomposition supervisors can act on)?

**Verified data.**
- **EBA EU-wide Transparency Exercise** — annual/semi-annual releases 2016–2025 (plus 2011–2015 predecessor exercises), bank-level CSVs (four-file structure with data dictionary and metadata), ~119 banks, 25 EU/EEA countries, highest consolidation; includes credit-risk exposures by IFRS 9 stage, NPLs, forbearance. Open download, no registration (eba.europa.eu). Verified 2026-07-20, including the 2024 CSV user guide.
- **EBA stress-test datasets** (2018/2021/2023/2025, open) for capital-headroom covariates; **EBA IFRS 9 monitoring reports** (2021, 2023) for institutional benchmarks. **UK note:** UK banks drop out of EBA exercises post-Brexit (verify last inclusion vintage at G1); the UK arm runs on BoE ACS/FSR aggregates and UK banks' Pillar 3 reports as a comparison layer, not the core panel.

**Nearest neighbours + delta.**
1. **Behn & Couaillier, "Same same but different: credit risk provisioning under IFRS 9" (ECB WP 2841; published as "Weak capital, weak provisions", *Journal of Accounting and Economics* 81, 2026)** — heterogeneity and capital-management motives, AnaCredit loan-level. *Delta: their data is supervisory-only and euro-area-loan-level; this is the reproducible public-data counterpart, extends past COVID into the rate shock and 2023 stress, and adds the predictive-content (staging→future NPL) test they do not run.*
2. **EBA IFRS 9 monitoring reports (2021, 2023)** — official descriptive monitoring, no panel econometrics, no prediction. *Delta: research design on the same underlying reporting universe.*
3. **Stress-test-based IFRS 9 work (e.g. Kund & Rugilo, JBF)** on transition impacts in EBA stress data. *Delta: transparency (actuals) not stress (projections); staging dynamics not capital impact.*

**Method sketch.** Assemble the 2016–2025 bank × reference-date × counterparty-country × portfolio panel; two-way fixed-effects variance decomposition of stage-2 shares (portfolio cell vs bank style); dynamic panel of stage-3 formation on lagged stage-2 inflows interacted with capital headroom; regime-split analysis using the CreditShift taxonomy transplanted to bank-level data; class-conditional discipline (stage-3 events are the minority class; evaluate prediction on them, per Section 3(l)). The abstract-carrying statistic (the style share of variance) gets the G2 confound attack first: mechanical denominators and portfolio-mix shifts.

**Ladder:** Journal of Financial Stability → JBF → Journal of Financial Intermediation. (Accounting frame variant: *Journal of Accounting and Economics* is where the nearest neighbour landed — a stretch target, not the plan.)

**Why it wins:** the public-data counterpart to a supervisory-data literature (the same "openness and coverage, never first linkage" positioning that survived on NEED, per A8); panel assembled once, reusable for any future EU bank paper; regulators are the natural audience and the data is theirs.

---

## CR-5. Credit Risk Without a Market: Predicting Local-Authority Financial Failure from the Public Record

**Segment: sovereign-adjacent · Tier 2 · Identification risk: moderate-high (small event count — designed around, not ignored)**

**Working title:** *"Section 114: Municipal Distress Without Default — An Early-Warning Model from England's Open Local-Government Accounts"*

**The gap.** England has produced a steady sequence of local-authority quasi-defaults — s114 notices (Northamptonshire 2018, Croydon, Slough, Thurrock, Woking, Birmingham, Nottingham, among others) — plus a much larger treated-but-uncounted margin: **42 authorities on Exceptional Financial Support since 2020-21, 30 in 2025-26 alone** (published lists). The credit-risk literature has essentially ignored it: US municipal distress prediction exists (ratings- and market-driven), but English LAs borrow from a government window (PWLB), not markets, so there is no spread to study — which is exactly why finance has looked away and why the early-warning question is open. Every input is public: audited (and, tellingly, *unaudited*) accounts, revenue/capital outturn returns, reserves, debt stock and terms, commercial-property acquisitions, council-tax collection rates. The audit backlog (hundreds of delayed/disclaimed opinions 2020–25) adds a second, self-referential question no one has posed: does losing audited information *itself* predict distress going unflagged until it is catastrophic?

**Research questions.**
- RQ1: How predictable were s114 and EFS events from prior-year public financials (reserves depletion rate, debt-to-spending-power, commercial-income dependence, collection rates)? Report class-conditional performance honestly (events are rare; per Section 3(l), marginal metrics would flatter).
- RQ2: Does the *composition* of PWLB borrowing (drawdown acceleration, maturity shortening, rate mix — monthly, by named authority) carry early-warning signal beyond the annual accounts?
- RQ3: Is audit delay/disclaimer an independent predictor of subsequent distress (information decay as a risk factor), and did distress concentrate where accounts had gone dark?
- RQ4: What would a PD/expected-loss framing imply for the implicit central-government guarantee — the contingent-liability number that never appears in any budget document?

**Verified data (all open).**
- **MHCLG local-authority revenue expenditure and financing, individual LA outturn** (annual, every English authority; capital outturn and receipts likewise) — verified live for 2024-25. **Council tax collection rates** (annual MHCLG statistics, arrears stock and in-year collection by LA).
- **PWLB lending facility current data** (pwlb.gov.uk, DMO) — monthly report by borrower: amounts advanced, interest rate, term; annual reports for stock. Verified 2026-07-20.
- **Exceptional Financial Support lists** — gov.uk collection, per-year named-authority support and capitalisation directions (2024-25 and 2025-26 pages verified). **s114 notices** — public record, individually dated.
- **Audit-delay record** — PSAA/NAO/FRC publications on outstanding and disclaimed opinions (assemble at G1; the backlog-reset legislation dates the regime).

**Nearest neighbours + delta.**
1. **US municipal fiscal-distress prediction literature** (public-administration and some finance work on ratings/defaults). *Delta: no market prices needed or available; English institutional design (s114/EFS as the event ladder) is unstudied in finance.*
2. **UK public-administration and NAO/parliamentary work on LA financial sustainability** (HCLG Committee reports; CIPFA resilience index — methodology public, index proprietary). *Delta: predictive modelling with credit-risk evaluation standards, PWLB behavioural signals, and the audit-information channel; a finance-journal, not PMM, treatment.*
3. **Arlingclose/LGC practitioner commentary** on s114 causes — narrative only. *Delta: quantified hazard, out-of-time validated.*

**Method sketch.** Panel of ~330 English authorities × 2010–2026; discrete-time hazard on the ordered event ladder (EFS application → capitalisation direction → s114), which multiplies the effective event count relative to s114-only (the same small-N discipline that made UK-2's ~30 suppliers workable); out-of-time validation (train pre-2022, test the 2023–26 wave); PWLB monthly features; audit-status covariates; MDE reporting for null claims. The known trap to design around: reserves and outturn data are *reported by the entity at risk* — triangulate against PWLB (creditor-side) and collection rates (transaction-side) which the authority cannot restate.

**Ladder:** Journal of Financial Stability → JBF → EJOR (early-warning methods variant). Public-economics fallback: Fiscal Studies.

**Why it wins:** an entire sovereign-adjacent asset class (£100bn+ PWLB book) with zero incumbent credit-risk literature, fully public inputs, and a policy audience (MHCLG, NAO, the new Local Audit Office) actively asking for exactly this early-warning capability; the audit-decay result is a genuinely new risk factor with transfer value to corporate settings.

---

## CR-6. Stretching the Chain: Mandated Payment-Practices Disclosure as a Corporate Distress Signal

**Segment: SME/corporate · trade credit · Tier 2 · Identification risk: moderate**

**Working title:** *"Stretching the Chain: Do a Firm's Own Payment Practices Reveal Its Distress? Evidence from the UK's Mandatory Disclosure Regime"*

**The gap.** Since April 2017, UK companies above size thresholds must report twice yearly — on a public gov.uk service with full-CSV download — their average days-to-pay, share of invoices paid late, and standard terms. The regime exists because of Carillion-style payables stretching (120-day terms before its 2018 collapse), and was toughened in 2024–25 (construction retentions added). The data has been used only for compliance monitoring and policy evaluation; **no academic paper tests its distress-signal content**: payables stretching is a classic textbook precursor of failure (liquidity extracted from the least-priced creditor class), the disclosure is mandatory and standardised, and the outcome record (Gazette insolvencies: Carillion, ISG 2024, Buckingham Group 2023, and every smaller reporter) is public and event-dated. The trade-credit literature (Petersen–Rajan through Barrot, Breza–Liberman) treats terms as financing choices; nobody has the panel of *self-reported payment behaviour* linked to the reporter's own subsequent credit outcome.

**Research questions.**
- RQ1: Do deteriorations in reported payment behaviour (days-to-pay drift, late-share spikes, terms lengthening) predict the reporter's subsequent insolvency, administration, going-concern flags, or covenant-adjacent distress (late filing, auditor change), 6–36 months ahead, beyond iXBRL financials?
- RQ2: Is the signal asymmetric — informative in sectors where trade credit is the marginal financing (construction, facilities, retail supply chains) and inert elsewhere?
- RQ3: Do firms game the disclosure (bunching below late-payment attention thresholds, terms redefinition, non-filing before failure — non-report itself as signal)? Compliance gaps are measurable against the CH population of in-scope firms.
- RQ4: What does reporter-side stretching imply for supplier-side exposure — an aggregate "trade-credit at risk" series by sector (the systemic framing, without needing buyer-supplier links).

**Verified data.**
- **Payment practices reporting service** (gov.uk "Check when large businesses pay their suppliers") — all published reports downloadable; duty applies to financial years from 6 April 2017, half-yearly, large companies/LLPs (statutory thresholds); regime amendments 2024–25 documented in the gov.uk consultation response and impact assessment. Verified 2026-07-20.
- **The Gazette / Insolvency Service** for outcomes (existing infrastructure); **Companies House iXBRL** for financial controls and the in-scope population (threshold tests computable from accounts).

**Nearest neighbours + delta.**
1. **Barrot (2016), *Journal of Finance*** (payment terms and firm dynamics, French trucking) and **Breza & Liberman (2017), *Journal of Finance*** (trade-credit regulation) — terms as financing/regulation. *Delta: mandated self-disclosure of realised payment behaviour, linked to the reporter's own failure; UK census scope.*
2. **"The impact of late payments on SMEs' access to finance" (Economic Modelling, 2024)** — victim-side consequences of late payment. *Delta: perpetrator-side signal content; distress prediction, not financing effects.*
3. **Government PPR impact assessment / post-implementation review (2023–25)** — compliance and prompt-payment policy evaluation. *Delta: no outcome linkage, no prediction, no gaming analysis.*

**Method sketch.** Panel of ~10–15k reporter-half-years; within-firm event-time paths of payment metrics into insolvency events (matched non-failing controls by sector-size); survival models with payment-behaviour covariates against iXBRL baselines (incremental AUC/PR on the minority class, class-conditional per Section 3(l)); bunching/manipulation tests at salient round numbers and the 30/60-day policy focal points; non-filing hazard. **Companies House dissolved-firm constraint check (G1):** outcomes come from the Gazette event record, not register presence, so the survival design is label-safe; the *covariate* panel (accounts of failed firms) persists in the CH filing history — verify retrieval for dissolved companies before committing (known to be the binding check, per Section 3(a)).

**Ladder:** JBF → Journal of Corporate Finance → IRFA.

**Why it wins:** a regulator-created dataset at the exact intersection of trade credit and distress that finance has not noticed; Carillion/ISG give the paper its motivating autopsies; every pipeline component (Gazette, iXBRL) already exists in the programme, and the "trade-credit at risk" series is a citable public good.

---

## CR-7. Complaints as Early Warning: Conduct Data, Redress Shocks, and Lender Exit in UK Consumer Credit

**Segment: consumer credit / conduct-credit interaction · Tier 2–3 · Identification risk: moderate-high**

**Working title:** *"Complained Out of Existence: Ombudsman Data and the Death of the UK High-Cost Credit Market"*

**The gap.** The UK ran a decade-long natural experiment the literature has not processed: an entire consumer-credit segment (payday/high-cost short-term credit: Wonga 2018, QuickQuid 2019, Provident home credit 2021, Morses, Amigo's wind-down) was extinguished primarily through **complaint-driven redress** rather than credit losses or funding — and the complaint pressure is publicly measured. The Financial Ombudsman Service publishes half-yearly firm-level complaint volumes and uphold rates (since H2 2013); the FCA separately publishes firm-level complaints data. The CFPB-based US literature (Begley–Purnanandam; the JAE disclosure paper) shows complaints data carries real information, but nobody has used the *UK* records, which are better for this question: uphold rates provide a quality-adjusted signal (not just volume), and the redress channel (complaint → FOS award → provision → equity depletion → exit) is a distinct, measurable failure mechanism with current policy salience (motor finance discretionary-commission redress, 2024–26, is the same machine running on a £bn scale; Consumer Duty July 2023 shifts the complaint-generation regime).

**Research questions.**
- RQ1: Do firm-level complaint surges and uphold-rate deteriorations predict lender exit/insolvency in consumer credit, ahead of accounts-based signals? (Class-conditional evaluation; exits are the minority class.)
- RQ2: Was the high-cost credit die-off loss-driven or redress-driven? Decompose failing lenders' balance-sheet deterioration (CH accounts: impairments vs redress provisions) — the autopsy the sector never received.
- RQ3: Did the Consumer Duty (July 2023) shift complaint volumes, uphold rates, or their information content (structural break test), and what does the motor-finance episode look like in real time through the same lens?
- RQ4: Is there a credit-supply externality — did complaint-driven exit measurably contract high-cost credit access (approvals proxies: BoE consumer credit aggregates, illegal-lending indicators from government research), the welfare margin regulators debate?

**Verified data.**
- **FOS business-specific complaints data** — half-yearly, firm-level, product-group volumes and uphold rates, downloadable (published since 2013; current releases and CSV access verified 2026-07-20); quarterly and annual aggregates alongside.
- **FCA firm-specific complaints data** (firm-level, half-yearly, by product group, open) — verified live.
- **Companies House accounts** for failed lenders (redress provisions visible in notes; administrators' reports filed on CH for the failures); **FCA register** for permissions/exit dating; **BoE Bankstats** consumer credit aggregates.

**Nearest neighbours + delta.**
1. **Begley & Purnanandam (2021), *Journal of Financial Economics*** ("Color and Credit") — CFPB complaints as service-quality measure across areas. *Delta: firm-level UK panel with uphold rates; outcome is lender failure, not area-level quality.*
2. **"Learning from peers: evidence from disclosure of consumer complaints" (Journal of Accounting and Economics, 2023)** — CFPB disclosure effects on firms. *Delta: UK institutions; redress (cash) channel, not reputation channel; exit margin.*
3. **FCA/academic work on payday regulation (price-cap evaluations, e.g. FCA occasional papers and the high-cost credit review)** — regulation-side; the complaint-redress death mechanism is undocumented in research. *Delta: the mechanism itself.*

**Method sketch.** Firm-half-year panel 2013–2026 joining FOS + FCA complaints to CH accounts and exit events; hazard models with complaint covariates against accounts-only baselines; case-study decomposition of the ~10 major exits (redress provisions vs impairments from filed accounts and administrators' reports); Consumer Duty structural-break analysis; motor-finance out-of-sample monitoring exercise (the paper's live-relevance hook). Identification honesty: complaints are endogenous to firm scale and product mix — the claim is *predictive content and mechanism decomposition*, not causal treatment of complaints (measurement-first, per programme learning 3(i)).

**Ladder:** JBF → IRFA → Journal of Financial Stability.

**Why it wins:** a completed natural history (the sector is actually dead — no anticipation risk), public firm-level conduct data no one has linked to failure, and a second live episode (motor finance) running now that makes the paper current rather than historical; bridges conduct regulation and prudential credit risk, a seam with almost no academic traffic.

---

## 8. Bench (considered, viable, not in the seven)

- **ECCTA filing reform as an information natural experiment (2027+).** Companies House software-only filing and mandatory profit-and-loss for small/micro companies will end abridged/filleted accounts — an economy-wide shock to SME credit information. Pre-registerable design (trade-credit terms, lending, BritCredit model performance pre/post); matures with implementation (from April 2027 per current CH timeline). Pairs with the snapshot panel. Park with a calendar trigger.
- **Fannie vs Freddie: a comparability audit of the two GSE datasets.** Same market, two administrative records; how much do PD/LGD/prepayment conclusions differ by dataset choice? UK-1a-style measurement paper; Fannie SFLPD is free-registration (user-action dependency, same class as the Freddie unblock). IJF-shaped; cheap once Fannie access is cleared. Bench until then.
- **Credit-union fragility from the FCA Mutuals Register × FSCS failure declarations.** Filed accounts free since 2019; ~90 FSCS credit-union defaults since 2002 give a real event set. Novelty risk: the McKillop–Wilson UK credit-union literature (some of it in JBF) must be scanned carefully before claiming space. Bench pending that scan.
- **Student loans as the UK's largest unsecured credit product (SLC statistics, Plan 5 reform).** Data is open and good; the Q1 *finance* fit is weak (natural homes are education/public economics). Not carried forward.

## 9. Deliberately not proposed

- **Anything on Registry Trust CCJ data** (paid, licence-restricted) or **UK Finance postcode lending** (discontinued 2021Q4, licensing unresolved — standing programme ruling).
- **BNPL credit risk** — no public UK data exists (FCA regulation lands 2026-27; revisit if a disclosure regime emerges).
- **HMDA/CFPB US consumer papers as primaries** — the US consumer space crowds fastest and duplicates no UK moat; CFPB complaints appear only as CR-7's methodological neighbour.
- **Sovereign ratings/CDS work** — saturated, no data moat.
- **Any design whose lead dataset is a survival panel from the current CH register alone** — the dissolved-firm constraint (Section 6) rules it out until the snapshot matures; CR-3 and CR-6 use Gazette *event* records precisely to stay label-safe.

## 10. Dataset verification log (2026-07-20)

| Dataset | Source | Coverage | Access | Status |
|---|---|---|---|---|
| MoJ Mortgage & Landlord Possession Statistics | gov.uk collection + CSV/vis tool | E&W, quarterly; court/LA-level CSVs from 2003; national to 1987 (Commons Library SN04769) | Open | Verified |
| FCA/BoE MLAR mortgage lending statistics | fca.org.uk / bankofengland.co.uk | Quarterly since 2007 Q1; long-run Excel; arrears bands, possessions | Open | Verified |
| Insolvency Service individual insolvency statistics | gov.uk | Monthly tables (months since Jan 2022 in current release); quarterly/annual much longer; instrument split | Open | Verified |
| Individual Insolvencies by Location, Age and Gender | gov.uk | Annual; E&W; LA/ward/constituency × age × gender | Open | Verified |
| IVA Outcomes and Providers | gov.uk | Annual; provider-level registrations and termination rates (2024, 2025 editions) | Open | Verified |
| The Gazette insolvency notices (WUP 2450/2451, dismissals 2461) | thegazette.co.uk/data + API | Companies/insolvency archive to 1998; structured feeds thinner pre-2010s; programme pull from 2022-01 | Open | Verified (petitioner-name coverage by year = G1 check) |
| EBA EU-wide Transparency Exercise | eba.europa.eu | 2016–2025 (predecessors to 2011); ~119 banks, 25 countries; IFRS 9 stages; 4-file CSV + dictionary | Open, no registration | Verified |
| EBA stress tests / IFRS 9 monitoring reports | eba.europa.eu | 2018–2025 / 2021 & 2023 | Open | Verified |
| MHCLG LA revenue & capital outturn (individual LA) | gov.uk | Annual, all English LAs (2024-25 live) | Open | Verified |
| PWLB lending data | pwlb.gov.uk (DMO) | Monthly advances by named borrower (amount, rate, term); annual reports | Open | Verified |
| Exceptional Financial Support lists | gov.uk collection | Per-year named authorities + capitalisation directions; 42 LAs since 2020-21, 30 in 2025-26 | Open | Verified |
| Council tax collection rates | gov.uk (MHCLG annual) | Annual by LA; in-year rates and arrears stock | Open | Known-open (pull at G1) |
| Payment practices reports | gov.uk check-when-businesses-pay-invoices | Half-yearly, FY from 6 Apr 2017, large companies/LLPs; full download | Open | Verified |
| FOS business-specific complaints data | financial-ombudsman.org.uk | Half-yearly firm-level volumes + uphold rates since 2013; CSV | Open | Verified |
| FCA firm-specific complaints data | fca.org.uk | Half-yearly firm-level by product group | Open | Verified |
| Census 2021 tenure (TS054), Land Registry PPD, BoE Bankstats, IMD | ONS/HMLR/BoE/MHCLG | Standard open releases | Open | Known-open |

**Novelty-scan sources consulted (nearest-neighbour searches by topic and data source, 2026-07-20):** Aron & Muellbauer (JUE 2016); Gross–Notowidigdo–Wang (REStat 2014); Spooner (J. Law & Society 2025); Franks & Sussman (Rev. Finance 2005); Behn & Couaillier (ECB WP 2841; JAcctEcon 81, 2026); EBA IFRS 9 monitoring reports (2021, 2023); Barrot (JF 2016); Breza & Liberman (JF 2017); Begley & Purnanandam (JFE 2021); "Learning from peers" (JAcctEcon 2023); plus policy/practitioner literatures confirming absence of academic incumbents for CR-1 (funnel), CR-3 (petitioner census), CR-5 (s114 prediction in finance), CR-6 (PPR distress signal), CR-7 (redress-exit mechanism). Full G3 nearest-neighbour searches remain mandatory per protocol before any manuscript claims novelty.
