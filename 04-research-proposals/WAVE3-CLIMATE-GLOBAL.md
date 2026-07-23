# Wave 3 — Global Climate Finance, Disclosure and Physical Risk (GC-1 to GC-6)

**Prepared:** 23 July 2026 · **Agent:** F5-W3C (deep-research pass, global climate finance / disclosure / physical risk axis)
**Scope:** headline-grade candidates only — cross-jurisdiction generality or a genuine national/global register, policy salience, a released artefact, and robustness to the base rate. Public data only. Q1 rigour per the programme standard.
**Signature opportunity exploited:** supervisory climate exercises and disclosure regimes now exist in many jurisdictions and their publication lags are ending; the programme's proven genre (UK-8's CBES backtest) becomes generalisable across jurisdictions for the first time.

**Non-duplication register (checked against RESEARCH-PROPOSALS.md, UK-FIRST-PORTFOLIO.md, NEXT-WAVE-\*.md):**
- UK-8 owns the CBES backtest. GC-1 does not re-run or re-critique CBES; it imports UK-8's protocol and treats the CBES verdict as one settled leg of a five-jurisdiction design.
- UK-19/CR-4 owns EBA transparency stage-2 discretion. GC-1 uses the EBA transparency panel only as a *realisation register* (realised sectoral NPL/stage-3 formation), not as an object of study.
- UK-6 owns mandatory TCFD → credit outcomes (staggered DiD, LLM disclosure scoring, UK). GC-5 reverses the arrow (realised event → was it disclosed?), claims no credit outcome, and extends cross-jurisdiction; corpus infrastructure is shared and the boundary is stated in the spec.
- UK-9 owns UK storms/floods → small-firm survival. GC-4 is a different jurisdiction (France) built on a register class the UK does not possess (state event certification plus a firm register that retains closed establishments).
- Proposal #16 owns NFIP take-up → mortgage credit supply; Proposal #1 uses NFIP claims as LGD covariates. GC-3 is claims-side actuarial validation of the Risk Rating 2.0 repricing — a different question on the same register, delta stated in the spec.
- Proposals #5 (damage-function uncertainty) and #6 (NGFS-scenario-vs-energy-crisis credit backtest) are respected: GC-2 audits the NGFS scenario *paths themselves* vintage-by-vintage, and GC-1 backtests the supervisory exercises' *own published projections*, not a researcher-constructed NGFS mapping.
- SUS-5 owns UK sovereign green; SUS-6/UK-32 own ETS wedges; excluded genres respected throughout (no greenium, no carbon-intensity cross-section, no ESG-ML-on-toy-data, no standalone CBES critique, no CDP / Munich Re NatCat / First Street dependence — all closed and excluded).

**Programme learnings applied:** Stage-0 identification checks named per candidate before any build (§3a); novelty scanned by topic and data source with deltas stated (§3b); the abstract-carrying statistic and its two most obvious confounds pre-named (§3c); MDE reporting wired into every potential null (§3f); class-conditional evaluation wherever the outcome is rare (§3l); administrative field-history checks before any state is read across time (§3m); measurement/validation altitude, not unearned causal claims (§3i).

---

## Portfolio at a glance

| # | Short title | Axis | Tier | ID risk | Primary target | Countries | Lead data status |
|---|---|---|---|---|---|---|---|
| GC-1 | Five supervisors, one verdict (cross-jurisdiction stress-test backtest) | Supervision | 1 (flagship) | low-moderate (measurement/validation) | Nature Climate Change (stretch) → J. Financial Stability | UK, EA, US, CA, AU | Open (exercise reports public; two legs' granularity UNVERIFIED — Stage-0) |
| GC-2 | Scenario drift (NGFS vintages vs six years of realisation) | Scenarios | 1 | low | Climate Policy → GEC | Global | Open (IIASA download terms UNVERIFIED — possible free-account unblock) |
| GC-3 | Repricing the flood (Risk Rating 2.0 claims backtest) | Physical risk / insurance | 1-2 | low-moderate | J. Financial Stability → JBF | US | Open (OpenFEMA; premium/rateMethod fields per verifier relay — Stage-0 confirm) |
| GC-4 | Certified catastrophes (CatNat × SIRENE × BODACC) | Physical risk / credit | 1-2 | moderate | J. Financial Stability → JBF | FR | Open (all three registers verified open 2026-07-23) |
| GC-5 | Did the flooded firms tell us? (disclosure veracity vs realised floods) | Disclosure | 2 | moderate | Global Environmental Change → Climate Policy | UK, DE/EU | Open (Copernicus EMS + EA layers open; DE corpus assembly cost) |
| GC-6 | The state as climate insurer (cross-country scheme payout panel) | Physical risk / public finance | 3 | low (measurement) | Climate Policy → GEC | ES, FR, UK, US, NO, DK | Mostly open aggregates (heterogeneous; Stage-0 scoping) |

---

## GC-1. Five Supervisors, One Verdict? The First Cross-Jurisdiction Backtest of Supervisory Climate Exercises

**Axis: supervision · Tier 1 · Flagship · Identification risk: low-moderate (validation design, no causal claim)**

**Working title:** *"Five Supervisors, One Verdict? Backtesting the First Generation of Supervisory Climate Exercises Against Realised Credit Outcomes"*

**The headline.** Between 2021 and 2023 five major supervisors ran their first climate exercises — the Bank of England (CBES), the ECB (2022 SSM climate stress test), the Federal Reserve (2023 pilot CSA), the Bank of Canada/OSFI (2021-22 pilot), and APRA (Climate Vulnerability Assessment). Several published near-term projections whose windows have now elapsed: the ECB's short-term disorderly-transition scenario covered a three-year horizon from 2022 and is fully realised; CBES's early-path projections were backtested by UK-8. Nobody — no supervisor, no academic — has confronted this first generation of exercises with what actually happened, and nobody has done it comparatively. The paper delivers the first cross-jurisdiction validation verdict on the supervisory climate-exercise apparatus, with a three-way verdict protocol (informative / uninformative / not-activated) that every future exercise can be scored against.

**Research questions.**
- RQ1: For each exercise that published near-term sectoral credit projections (loss rates, PD shifts, or sector risk rankings), do realised sectoral credit outcomes 2022-2026 (insolvency rates, NPL/stage-3 formation, rating-implied default rates) match the projected ordering or magnitudes, under pre-registered baseline conventions?
- RQ2: Where an exercise cannot be scored — because the published output is aggregate-only or qualitative (the Fed pilot), or because the realised shock does not resemble the scenario shock — what exactly blocks validation, and is the blockage a publication choice or a design property? (The "not-activated" verdict: distinguishing *wrong* from *never tested*.)
- RQ3: Does information content, where measurable, covary with exercise design (bottom-up bank-run vs top-down supervisor-run; sector granularity; scenario vintage; disclosure of numeric outputs)? With at most five exercises this is a structured comparison, reported descriptively, not a regression.
- RQ4: What minimum publication standard would make the next generation of exercises backtestable at all — a concrete, checkable list derived from what blocked RQ1/RQ2, addressed to the NGFS/FSB redesign window?

**Lead datasets (access as verified 2026-07-23 unless flagged).**
- **ECB 2022 climate risk stress test**: aggregate results report (8 July 2022) plus annexes, public PDFs on bankingsupervision.europa.eu; 104 banks, 41 in the bottom-up Module 3; includes a short-term (3-year) disorderly-transition scenario with frontloaded carbon-price rise — the window is now fully elapsed. Bank-level results were NOT published; sectoral projected-loss detail exists in the report/annexes, chart-and-table granularity to be enumerated at Stage-0 (digitisation machinery from UK-8 transfers, including the Monte Carlo perturbation-safety check). VERIFIED open.
- **Fed pilot CSA**: "Pilot Climate Scenario Analysis Exercise: Summary of Participants' Risk-Management Practices and Estimates" (May 9, 2024), federalreserve.gov, aggregate and largely qualitative, six BHCs, explicitly heterogeneous approaches. VERIFIED open. Expected verdict: not quantitatively scoreable — this is itself a finding for RQ2/RQ4, pre-registered as such.
- **Bank of Canada/OSFI pilot** (report January 2022) and **APRA CVA** (results/insights November 2022): both public; sectoral granularity and whether numeric PD paths/loss projections are machine-readable UNVERIFIED — Stage-0 check before the legs are committed. If either fails the granularity test it moves to the RQ2 registry rather than the RQ1 backtest.
- **CBES leg**: imported from UK-8 (submission-ready); no new CBES computation.
- **Realisation registers** (all open): Eurostat quarterly bankruptcy declarations by NACE; EBA transparency exercise NPL/stage-3 by counterparty sector 2022-2025 (in-house machinery from UK-19/CR-4, used here purely as outcomes); ESMA CEREP default/transition statistics; Canada OSB insolvency statistics by NAICS (open); ASIC insolvency statistics by industry (open); UK realisations already built in UK-8. Exact vintage and sector-mapping tables enumerated at G1.

**Nearest neighbours + delta.**
1. **UK-8 (this programme)** — the only existing backtest of any supervisory climate exercise's credit projections, single jurisdiction. *Delta: generalisation to five jurisdictions plus the comparative design layer and the three-way verdict protocol; UK-8 is a component, not a competitor.*
2. **NGFS, "Not too late — confronting the growing odds of a late and disorderly transition" (September 2022)** — compared scenario price paths with the 2022 energy crisis; no credit-loss confrontation, no supervisory-exercise scoring (this is the same reference against which UK-8's novelty claim was narrowed, A11 — the narrowing is inherited verbatim here).
3. **Acharya, Berner, Engle et al., "Climate Stress Testing" (Annual Review of Financial Economics 2023)** — framework critique of climate stress testing; conceptual, forward-looking, no ex-post validation. *Delta: this paper computes the validation the critique calls for.*
4. **Proposal #6 (this programme, bench)** — NGFS disorderly scenario mapped by the researcher to 2022-23 European crisis outcomes. *Delta: GC-1 scores the supervisors' own published institutional projections, not a researcher-constructed scenario mapping; different object, different accountability question.*
A dedicated G3 topic-and-data-source search ("ex-post evaluation climate stress test", "climate scenario realised outcomes", per-exercise citation chasing) is mandatory before any "first" claim ships; the in-session scan found no incumbent, but the sweep was interrupted and MUST be re-run at G3 (§3b).

**The pre-specifiable attack (§3c).** The abstract-carrying statistic is the cross-exercise verdict (likely of the form "no first-generation exercise's near-term sectoral projection was positively informative, and three of five could not be tested at all"). The two obvious confounds, attacked before any construction defence: (i) **baseline-convention sensitivity** — UK-8's own headline flipped under its fourth baseline convention; here the full lattice of defensible baselines (raw levels, pre-trend counterfactuals per sector, cross-sector demeaning) is enumerated and pre-registered per jurisdiction *before* any correlation is computed, and the verdict must be stated at the level of the convention lattice, not a preferred cell; (ii) **the activation confound** — 2022-24 realisations were driven by an energy-price and rate shock, which resembles a disorderly transition in some price channels (fossil input costs) and not others (no carbon-price jump). A pre-specified scenario-resemblance test (realised paths of the exercise's own scenario variables vs the scenario's assumed paths) gates every leg: a leg whose scenario was not activated receives "not-activated", never "wrong". This gate is the paper's central epistemic contribution and its main defence.

**Method sketch.** (1) Enumerate, per exercise, every published near-term (≤5y) credit-relevant projection; digitise chart-only objects with perturbation-safety certificates (UK-8 machinery). (2) Build the jurisdiction-specific realisation panels from the open registers above, with pre-registered sector concordances (NACE/NAICS/ANZSIC to exercise sectors) and the UK-8-style all-defensible-groupings robustness sweep. (3) Score each leg: ordinal (rank correlations with exact small-sample inference and pre-computed minimum detectable rank correlation at n = number of sectors, reported beside every estimate, §3f) and, where magnitudes exist, calibration ratios. (4) Apply the activation gate. (5) Comparative layer: a structured design-features table against verdicts. (6) Released artefact: the digitised cross-exercise projection dataset, concordances, realisation panels, and protocol code, versioned so the 2025-26 exercises (Fit-for-55 one-off, later CSTs) can be scored as their windows elapse.

**Stage-0 identification check (before any build).** (a) Confirm the ECB report/annexes contain sector-resolved short-term projections recoverable at usable precision (enumerate the actual tables/charts against the PDF on disk); (b) confirm BoC/OSFI and APRA numeric granularity; (c) confirm the realisation registers' sector resolutions actually intersect each exercise's sector list with ≥8-10 comparable cells, else the MDE floor makes the leg unreportable and it moves to RQ2. If (a) fails the flagship is not viable in backtest form and collapses to the RQ2/RQ4 registry paper — that decision is taken at Stage-0, not after a pipeline exists.

**Target ladder:** Nature Climate Change (earned only if ≥3 legs are quantitatively scoreable and the verdict is clean and general) → Journal of Financial Stability → Climate Policy.

**Impact.** This is the highest-salience validation question in climate finance: the entire supervisory climate apparatus rests on exercises whose information content has never been measured, the NGFS has committed to a methodology revision by end-2026, and Basel/FSB scenario-analysis guidance is being rewritten now. A five-jurisdiction verdict, delivered with a reusable scoring protocol and a released dataset, lands directly in that window; the "not-activated" verdict machinery gives supervisors a constructive standard (publish scoreable near-term outputs) rather than another critique, which is exactly the constructive positioning the crowded critique niche lacks. Cross-jurisdiction generality is built in; the base-rate discipline (MDE floors on small sector counts) is built in; the artefact outlives the paper.

**Honest risk.** The paper may find that only two legs (CBES via UK-8, ECB) are quantitatively scoreable, making "five supervisors" a framing risk — mitigated because the untestability of the other legs is itself a documented, policy-relevant result, but a referee may still read it as thin; the comparative layer (RQ3) is descriptive at n≤5 and must never be dressed as inference; the activation gate could end up classifying *every* leg as not-activated, in which case the paper's finding is "the first generation of exercises has not yet been tested by events and cannot be tested from what was published", which is publishable in Climate Policy but not in Nature Climate Change; and the G3 novelty sweep was interrupted this session and must be re-run before any first-mover claim is drafted.

---

## GC-2. Scenario Drift: Six Years of NGFS Vintages Against Realisation

**Axis: scenarios · Tier 1 · Identification risk: low (forecast-evaluation design)**

**Working title:** *"Scenario Drift: What Six Years of Realised Data Say About Five Vintages of the NGFS Scenarios"*

**The headline.** The NGFS scenarios steer climate risk management at more than a hundred central banks and supervisors, and have been through five-plus vintages since June 2020. The first 5-year node of the earliest vintages (2025) has now been realised, and six years of annual realisations (carbon prices, energy mix, emissions, macro) are on the books. No independent, vintage-resolved audit of the scenario paths against realisation exists — the NGFS's own September 2022 note compared price paths with the energy crisis, and the critique literature (retracted damage function, "Emperor's New Climate Scenarios") attacks methodology, not track record. The paper is the first systematic realisation audit: which scenario×variable cells were evaluable as near-term forecasts, how large were the errors, in which direction, and — the sharpest question — do successive vintage revisions move toward realisations (learning) or with them (chasing)?

**Research questions.**
- RQ1: Construct the evaluability taxonomy: which NGFS scenario×variable cells are legitimately scoreable against realisation near-term (Current Policies / NDC-class scenarios, whose 2020-2026 segments are forecasts in all but name) and which are counterfactual by construction (Net Zero paths) and must not be scored? This taxonomy is the methodological contribution and the answer to the "scenarios are not forecasts" objection — it is conceded structurally, cell by cell, before any number is computed.
- RQ2: On the evaluable cells: how do realised carbon prices (World Bank dashboard), energy mix (Ember/EI), CO2 (Global Carbon Budget/EDGAR), and GDP (IMF) compare with the vintage paths at the realised nodes — bias, magnitude, and whether realisations fall inside the cross-model spread the vintages themselves published (a coverage-style evaluation, the programme's core competence transplanted from conformal credit work)?
- RQ3: Vintage dynamics: when Phase N+1 revises a path, does the revision anticipate subsequent realisation or track already-realised news? A revision-vs-realisation event framework (standard in forecast-revision econometrics, never applied to climate scenario vintages).
- RQ4: Credit translation (bounded): for the cells banks actually consume in IFRS 9 overlays and exercise inputs (carbon price, energy prices, GDP), what would a user of vintage V in year T have assumed vs received — a decision-relevant error register, not a credit-loss claim.

**Lead datasets.** NGFS scenario data, all vintages, hosted at IIASA (Phase I 2020 through Phase V 2024 and any later release; the May 2025 short-term scenarios join the register as future evaluees). **Access status: publicly downloadable; whether bulk download requires a free IIASA account, and whether the licence permits redistributing derived path panels, are UNVERIFIED — documented as a possible user-side (free-account) unblock and a Stage-0 licence check; if redistribution is restricted the artefact ships as a build recipe, the UK-M2/SFLLD pattern.** Realisation sources, all verified-open genre staples: World Bank Carbon Pricing Dashboard, Ember yearly electricity data, EDGAR (JRC) and Global Carbon Budget emissions, IMF WEO, IEA free series where licence-clean. Annual-vs-5-yearly resolution of IAM outputs (and the annual NiGEM macro layer in later vintages) is a Stage-0 enumeration item, because it determines which cells are scoreable at which dates (§3a).

**Nearest neighbours + delta.**
1. **NGFS, "Not too late" (September 2022)** — the self-comparison; single episode, selective variables, no vintage resolution, no revision analysis. *Delta: independent, comprehensive, vintage-resolved, with a pre-registered evaluability taxonomy and coverage-style scoring.*
2. **Proposal #5 (this programme, bench)** — damage-function uncertainty propagated to credit losses. *Delta: GC-2 audits realised path errors, not damage-function specification; no overlap in computation.*
3. **Scenario-plausibility critiques (Trust et al. "Emperor's New Climate Scenarios"; Pielke/Ritchie on scenario misuse)** — methodological/polemical, no realisation scoring of NGFS vintages. *Delta: the track-record audit they gesture at but never compute.*
G3 sweep required for any 2025-26 academic incumbent (the field moves fast and an interrupted in-session scan is not evidence of absence).

**The pre-specifiable attack (§3c).** The abstract-carrying statistic is the headline error/coverage figure on the evaluable cells (e.g., "realised carbon prices fell below every Current-Policies-class vintage path in X of Y jurisdictions-years, outside the published model spread in Z"). The two obvious confounds, attacked first: (i) **cell selection** — scoring only cells where scenarios did badly; killed by pre-registering the complete evaluable-cell census from the taxonomy in RQ1 before any scoring, and reporting all of it; (ii) **aggregation mismatch** — comparing a global-average scenario variable against a jurisdiction realisation (or an EU ETS price against a "shadow carbon price" that includes implicit prices) manufactures error; killed by a pre-specified variable-definition concordance with the scenario documentation's own definitions, checked against the files on disk before scoring (§3m: the variable's construction history is itself an instrument).

**Method sketch.** Build the vintage×scenario×variable×region×year panel; apply the taxonomy; score bias/MAE and spread-coverage per cell; revision-dynamics regressions on the vintage sequence; the user-error register for RQ4. Released artefact: the evaluability-tagged panel (or build recipe, licence-dependent) plus scoring code, designed to re-run annually as nodes realise — a standing public scoreboard, which is the citation engine.

**Target ladder:** Climate Policy → Global Environmental Change → International Journal of Forecasting (methods variant centred on the evaluability taxonomy and coverage scoring).

**Impact.** The NGFS revision lands end-2026; every supervisor consuming scenarios, and every critic, currently argues from methodology rather than track record. A neutral, reproducible, vintage-resolved scoreboard changes the terms of that debate and is the natural citation for both sides; the coverage-style scoring connects it to the programme's methods identity, and the annually-re-runnable artefact gives it a life beyond the first paper. It is also the cheapest candidate in this wave: no digitisation, no matching, all realisation sources already familiar.

**Honest risk.** The evaluability taxonomy may leave few cleanly scoreable cells (5-yearly IAM steps, definitional mismatches), shrinking the empirical core; the licence may force recipe-only release; the NGFS may publish its own vintage retrospective inside the window (a real race risk — mitigated by the independence and revision-dynamics layers, which a self-audit will not run); and the paper must resist every temptation to over-claim from six years of a forty-year path — the near-term evaluability concession must be total or the "scenarios are not forecasts" referee wins.

---

## GC-3. Repricing the Flood: Did Risk Rating 2.0 Buy Predictive Accuracy?

**Axis: physical risk / insurance · Tier 1-2 · Identification risk: low-moderate**

**Working title:** *"Repricing the Flood: A Claims-Side Backtest of the Largest Climate Risk Repricing in Public Insurance"*

**The headline.** In October 2021-April 2022 FEMA replaced the NFIP's 50-year-old zone-based rating with Risk Rating 2.0, repricing about 4.7 million policies onto property-level modelled risk — the largest actuarial climate-risk repricing ever executed by a public institution. The ensuing literature studies its effects on take-up, affordability, and housing markets. Nobody has asked the prior question: **did the new prices actually track realised risk?** Five loss years (2022-2026, including Ian, Idalia, Helene and Milton) have now accrued on OpenFEMA's open claims register. The paper is the first public claims-side validation: does the RR2.0 premium, as a risk score, rank realised claim frequency and severity better than the legacy rating it replaced — and for whom?

**Research questions.**
- RQ1: Using the phase-in overlap (legacy-rated and RR2.0-rated policies coexisting in the same years and places during the renewal transition), does the RR2.0 premium ordering predict realised 2022-2026 claim incidence and severity better than the legacy premium/zone ordering, within fine geography?
- RQ2: Where does the repricing add discrimination — inland pluvial and outside-SFHA risk (RR2.0's stated rationale) vs coastal surge — and where does it not?
- RQ3: Distributional validation: did repricing move premiums toward realised risk uniformly, or does premium-to-realised-loss alignment differ across income/social-vulnerability strata (CDC SVI, census tract) — the equity question asked with realisations rather than modelled risk?
- RQ4: What does the validated (or refuted) premium signal imply for the mortgage-credit literature consuming NFIP premiums as a risk shock (the Keys-Mulder class of designs) — a measurement-validity service result.

**Lead datasets.** **OpenFEMA "FIMA NFIP Redacted Claims" v2** (millions of claim records; paid building/contents amounts, date/year of loss, flood zone, geography to census tract with rounded coordinates) and **"FIMA NFIP Redacted Policies" v2** (tens of millions of policy-year records). Access: OpenFEMA is open API/CSV, no registration, standing open-data terms. **Verifier relay (this session, transcript interrupted): the Policies v2 schema carries `totalInsurancePremiumOfThePolicy` and `rateMethod` fields — the pair needed to identify RR2.0-rated vs legacy-rated policies and their premiums. Status: relayed, not independently re-checked — Stage-0 MUST confirm the field semantics (does `rateMethod` cleanly separate RR2.0 from legacy across the phase-in?) and row counts against the live schema docs.** fema.gov blocked in-session fetch (HTTP 403 on the dataset page), so the access log records the API route, not the page. Covariates: FEMA NRI, CDC SVI, census tract shapefiles (all open).

**Nearest neighbours + delta.**
1. **Keys & Mulder (NBER/JF-adjacent, 2020-2024)and Ge et al.** — RR2.0/premium effects on take-up, housing prices, mortgage outcomes. *Delta: they treat the premium as the shock; GC-3 validates the premium against realised claims — the input-validity question their designs assume away.*
2. **Wing et al. and the flood-model validation literature (Nature Sustainability/NCC)** — validate hazard models against claims, not the deployed premium schedule. *Delta: the regulatory price, not the research model, is the object; the phase-in overlap is the design.*
3. **GAO / FEMA OIG / CRS reviews of RR2.0** — process and affordability audits; no claims-side predictive validation located in-session (interrupted sweep; full G3 search mandatory, including actuarial venues — Variance, NAAJ — where a FEMA-adjacent validation could plausibly appear first).
4. **Programme boundary:** Proposal #16 (take-up → credit supply) and Proposal #1 (LGD) are consumers of this register, not validators of the price; GC-3 feeds both.

**The pre-specifiable attack (§3c).** The abstract-carrying statistic is the discrimination gain (or absence): RR2.0-vs-legacy ranking performance on realised claims. The two obvious confounds, attacked first: (i) **selection into rating regime** — during phase-in, which policies are RR2.0-rated is not random (new policies first, renewals staggered, and repriced households selectively lapse); the design must compare within geography×cohort cells, model the lapse margin explicitly, and pre-specify the comparison population (the take-up literature documents exactly this margin — it is the confound, not a nuisance); (ii) **event concentration** — 2022-2026 losses are dominated by a handful of hurricanes; leave-one-event-out (Ian, Helene, Milton) and cluster-by-event inference are pre-registered as the first robustness pass, and the headline must survive the deletion of the single largest event or be stated as event-conditional. Class-conditional discipline throughout (§3l): claim incidence is a rare event (~1%/year); marginal accuracy metrics would flatter — evaluation is on the claim class, with MDE floors reported for every null (§3f).

**Method sketch.** Build policy-year × claims joined panels at census-tract×cohort resolution; discrimination and calibration of premium-as-risk-score by rating regime (rank/lift on claim class, severity regressions); difference-in-discrimination across the phase-in overlap; heterogeneity by hazard type and SVI; the RQ4 service tables. Released artefact: full build recipe plus tract-level validation aggregates (the rows are open data, so aggregates ship freely).

**Stage-0 identification check.** (a) Confirm `rateMethod`/premium field semantics and the feasibility of a clean legacy/RR2.0 split during overlap years against the live data dictionary; (b) confirm the claims-policies join is workable at tract×cohort resolution given redaction (no stable property key is expected — the design is cell-level, and the cell must be shown to hold enough policies per cell before any build); (c) count realised claim events per cohort-year to size the class-conditional power floor. Any failure demotes the paper to a claims-only descriptive audit, decided at Stage-0.

**Target ladder:** Journal of Financial Stability → Journal of Banking & Finance → Climate Policy (Nature Sustainability becomes reachable only if the distributional-validation result in RQ3 is strong and clean; do not plan on it).

**Impact.** RR2.0 is the template every jurisdiction cites when debating risk-reflective flood pricing (UK Flood Re exit path, EU protection-gap debate), and its critics and defenders both argue from affordability, not accuracy; the first realised-claims verdict on whether the repricing bought predictive power reframes a live congressional fight (NFIP reauthorisation cycles) with public data. The measurement-validity service to the mortgage-climate literature (RQ4) gives it academic legs beyond the policy moment, and the register is a genuine national-scale open microdata asset of the class the programme's US methods work has already shown it can industrialise.

**Honest risk.** Redaction may make the effective analysis cell coarser than the pricing signal, biasing toward a null whose MDE must then be front-and-centre (§3f); the phase-in selection margin may not be fully controllable with public fields, in which case the paper must retreat to descriptive premium-vs-loss alignment by regime (still publishable, less sharp); five loss years against a catastrophe-driven loss distribution is a short window and the event-conditional caveat may end up carrying the abstract; and the actuarial-venue novelty sweep is genuinely outstanding.

---

## GC-4. Certified Catastrophes: Firm Failure After Forty Years of State-Recognised Disasters in France

**Axis: physical risk / credit · Tier 1-2 · Identification risk: moderate**

**Working title:** *"Certified Catastrophes: The CatNat Register, Firm Survival, and the Credit Footprint of Compensated Disasters in France"*

**The headline.** France runs the world's oldest and most complete state disaster-certification register: since 1982, every commune-level natural-catastrophe recognition ("arrêté CatNat") — flood, drought, storm — is a dated legal act, published and archived in the open GASPAR base, and certification is the legal trigger for the mandatory CatNat insurance regime's compensation. France also publishes what the UK cannot: a firm register (SIRENE) that *retains closed establishments with their cessation state*, and an open insolvency event record (BODACC procédures collectives). The join of these three open registers — certified event × establishment × failure — has never been built. It yields the first census-scale measurement of firm failure after state-certified disasters in a regime where compensation is universal by law, and (pending one Stage-0 fact) a rare quasi-experiment: communes that applied for certification and were refused experienced the hazard without the compensation trigger.

**Research questions.**
- RQ1: Across four decades and thousands of certified events, what is the measured excess failure (procédures collectives) and establishment-closure margin among exposed firms in certified communes, at what horizon, and in which sectors — the census-scale base-rate fact the literature models but has never measured on realised events at this coverage?
- RQ2: Does the compensated regime mute the failure response relative to comparable uncompensated shocks — exploiting refused certification requests (same hazard, no trigger) if the refusal record is usable, else severity-matched uncertified neighbour communes, stated associationally?
- RQ3: Heterogeneity that policy can act on: drought (the fastest-growing CatNat peril, subsidence) vs flood; firm age/size/leverage (iXBRL-equivalent French filings are not open at scale — covariates come from SIRENE structure, not accounts, stated plainly); repeat-certification communes (the chronic margin).
- RQ4: Measurement service result: how much of measured "disaster impact" in firm data is timing artefact of the certification process itself (certification dates vs event dates are both in GASPAR — the administrative-lag structure is measurable and must be, §3m)?

**Lead datasets (all VERIFIED open 2026-07-23).**
- **GASPAR / arrêtés de catastrophe naturelle**: data.gouv.fr open datasets (per-declaration rows: commune INSEE code, peril, event start/end dates, arrêté dates), coverage July 1982 onward; multiple current exports exist and the authoritative current-vintage file is a Stage-0 selection item. VERIFIED open (Licence Ouverte).
- **SIRENE (INSEE)**: monthly stock files, ~43M establishments including closed ones in current state, addresses and NAF activity codes, Etalab 2.0 licence, no registration. VERIFIED open. The retained-closure property removes the Companies House dissolved-firm constraint that blocks the UK sibling designs (§6 of the programme report) — this is the single strongest data reason to run this paper in France.
- **BODACC (DILA)**: procédures collectives (sauvegarde, redressement, liquidation) as open data/API under Licence Ouverte 2.0; free reuse from April 2017, with bulk archives extending earlier — the usable historical depth of parsed collective-procedure records is a Stage-0 enumeration item. VERIFIED open.
- **Géorisques hazard layers** (flood zonage: AZI/PPRI/TRI) for exposure conditioning within commune — open; exact layer choices at G1.

**Nearest neighbours + delta.**
1. **Banque de France WP #1022, de l'Estoile, Kerdelhué & Verdier, "Container or Content: from Flood Hazards on Firms' Physical Assets to Credit Risks" (December 2025)** — a digital-twin *simulation* of French firms' flood exposure propagated to LGD/PD. *Delta: WP1022 models potential losses ex ante; GC-4 measures realised failures ex post against the certification register — the validation counterpart, and it can test WP1022's own exposure rankings against outcomes. Verified in-session; this is the key nearest neighbour and it confirms the space is live but the realised-outcome census is unoccupied.*
2. **UK-9 (this programme, queued)** — UK storms/floods and small-firm survival. *Delta: different jurisdiction, and a register class the UK lacks (legal certification + retained closures); the two papers become a deliberate cross-country pair, which is the wave's generality claim.*
3. **The international disasters-and-firms literature (US county designs; Rehse et al.; insurance-payout studies)** — none has a state certification register with a refusal margin at 40-year national coverage. *Delta: the register itself.* A thorough French-language sweep (CCR-funded work, Banque de France, CEPII, INSEE analyses of CatNat and firm outcomes) is MANDATORY at G3 — the in-session sweep was interrupted, and this candidate carries the wave's highest crowding uncertainty precisely because the data is good.

**The pre-specifiable attack (§3c).** The abstract-carrying statistic is the excess-failure estimate after certified events. The two obvious confounds, attacked first: (i) **certification endogeneity** — certification requires a commune request and a severity finding, so certified communes are selected on damage; the RQ2 refusal design addresses it head-on if usable, and otherwise every headline number must be presented as "failure after certified events" (a measurement claim about the compensated-event population), never "the effect of disasters" — the §3i altitude discipline, decided before drafting; (ii) **exposure misassignment** — commune-level treatment on establishment-level outcomes; conditioned by Géorisques zonage within commune, with the coarseness bounded and reported (the UK-1a template: the join's failure modes are themselves documented contributions).
**Stage-0 identification checks:** (a) does GASPAR's open export include *refused* demandes (the quasi-experiment lives or dies here — if absent, RQ2 falls back to severity-matched neighbours and the paper's causal ambition is cut at Stage-0); (b) BODACC parsed depth by year (an §3m field-history census by calendar year before any pre-2010 claim); (c) SIRENE closure-date semantics across register reforms (the 2017 SIRENE 3 break).

**Method sketch.** Event-study hazard framework at establishment level around certified event dates (staggered, many events, modern staggered-DiD estimators with the certified-population caveat); class-conditional evaluation (failures are rare, §3l); MDE for every null; the RQ4 administrative-lag audit; the WP1022 confrontation as a companion table (their exposure ranking vs realised failure ordering). Released artefact: the CatNat×SIRENE×BODACC build recipe and event-level aggregate panel (all-open inputs mean shippable aggregates), the reusable asset for any future European physical-risk-credit work.

**Target ladder:** Journal of Financial Stability → Journal of Banking & Finance → Global Environmental Change (distributional/chronic-drought framing).

**Impact.** Physical-risk-to-credit is the axis where supervisors have models and no realised-outcome censuses; France's register is the best in the world for building one, and it is fully open. The paper delivers the realised-outcome benchmark that the simulation literature (including the Banque de France's own) needs to validate against, generalises the programme's UK small-firm machinery across a border (the wave's stated generality test), and the drought/subsidence margin speaks to the fastest-growing, least-studied compensated peril in Europe. The refusal-margin design, if it survives Stage-0, is the sharpest compensation-regime evidence available anywhere on public data.

**Honest risk.** Highest crowding uncertainty in the wave (good French data attracts good French economists; the G3 French-language sweep is decisive and could kill the headline claim); the refusal record may not be public in usable form, demoting RQ2; commune-level treatment is coarse; firm-level financials are not attachable at scale, capping mechanism claims; and the multi-decade BODACC depth may in practice start in the 2000s, shortening the census against the register's 1982 ambition.

---

## GC-5. Did the Flooded Firms Tell Us? Verifying Mandatory Climate Disclosure Against Realised Floods

**Axis: disclosure · Tier 2 · Identification risk: moderate**

**Working title:** *"Did the Flooded Firms Tell Us? An Ex-Post Veracity Audit of Mandatory Physical-Risk Disclosure in the UK and the EU"*

**The headline.** Mandatory climate disclosure regimes (UK TCFD-aligned rules from FY2021-22; EU NFRD/CSRD) exist to inform markets about exposure before it materialises. Since the mandates began, Europe has run the realisations: the July 2021 German floods, UK storms Babet/Henk/Bert and successive winter floods, the 2023-24 Emilia-Romagna and Valencia events. Every one is mapped as open data (Copernicus EMS rapid-mapping flood extents; EA recorded flood outlines). Nobody has joined the two directions: take the firms whose premises were verifiably inside realised flood extents, and read what their *prior* mandatory disclosures said. The paper delivers the first ex-post veracity/completeness audit of mandatory physical-risk disclosure against realised events, cross-jurisdiction — the disclosure-regime backtest, sibling to GC-1's exercise backtest.

**Research questions.**
- RQ1: Of mandatorily-disclosing firms with premises inside subsequently-realised flood extents, what fraction had disclosed flood/physical risk at all, and at what specificity (boilerplate vs site/geography-specific), before the event? The veracity rate is the abstract-carrying number.
- RQ2: Does disclosure respond *after* the event (learning), with what lag and durability — and is the response specific (the flooded exposure) or generic (more boilerplate)?
- RQ3: Cross-regime comparison: UK TCFD cohort vs EU (German large-firm) reporters under NFRD/CSRD — does regime design (prescriptive TCFD pillars vs double materiality) correlate with pre-event veracity? Descriptive at two regimes, stated as such.
- RQ4: The materiality defence, tested rather than assumed: veracity conditional on the flooded sites' share of the group's premises footprint — because "one flooded warehouse need not be material" is the referee's first objection and must be the paper's first table.

**Lead datasets.**
- **Realised extents**: Copernicus EMS Rapid Mapping activation archive (e.g., EMSR517, July 2021 Germany; dozens of European flood activations 2021-2026) — vector delineation/grading products publicly viewable and downloadable (VERIFIED via activation pages in-session; the bulk-download route and any click-through terms to be logged at Stage-0 without account creation); **EA recorded flood outlines** (open, in-house from the flood/EDM pipelines).
- **Disclosure corpora**: UK — Companies House accounts bulk + FCA NSM annual reports (open; the same corpus infrastructure UK-6 will build — shared, with the boundary stated below); Germany/EU — Unternehmensregister/Bundesanzeiger filings (free access to filings exists; bulk/API terms and any rate limits are UNVERIFIED — Stage-0, no account creation; fallback is the CSRD first-wave PDF corpus from issuer sites for the treated set only, which is small).
- **Premises**: UK — the programme's address/UPRN machinery; Germany — establishment addresses are the weak link (no SIRENE equivalent in the open; options: OpenCorporates-class sources are excluded, so the German leg conditions on registered addresses and self-disclosed site lists, with the coverage cost measured and reported, UK-1a-style).

**Boundary with UK-6 (explicit).** UK-6 asks whether mandated disclosure moved *credit outcomes*, identified off the staggered rollout. GC-5 asks whether disclosure was *true and complete* against realised hazards, claims no credit outcome, uses events (not rollout) as the clock, and adds the EU leg. Shared: corpus assembly and LLM scoring machinery (bounded-uncertainty scoring per the programme's standard). If UK-6 starts first, GC-5 consumes its corpus; if GC-5 starts first, the corpus is built once to serve both. This is an infrastructure seam, not a topical overlap; both specs state it.

**Nearest neighbours + delta.**
1. **US disclosure-truthfulness work (SEC comment-letter studies; 10-K climate-risk mention studies, e.g. the wildfire/flood mention literature)** — voluntary/US, mention-counting, no realised-extent join. *Delta: mandatory regimes, premises-level realisation join, veracity conditional on materiality.*
2. **UK-6 (this programme)** — see boundary above.
3. **Copernicus EMS impact-assessment grey literature** — maps events, never joins to disclosure. *Delta: the join is the paper.*
The G3 sweep must specifically search accounting venues (JAR/JAE/TAR climate-disclosure work) for any ex-post-event disclosure audit — the in-session sweep was interrupted.

**The pre-specifiable attack (§3c).** The abstract-carrying statistic is the pre-event veracity rate. The two obvious confounds, attacked first: (i) **the materiality defence** (RQ4, designed in as the first table, with the headline restricted to firms whose flooded footprint clears a pre-registered materiality proxy); (ii) **corpus censoring** — firms outside the mandatory cohorts, group-level filings for establishment-level events, and PDF extraction failures all masquerade as non-disclosure; the measurement protocol must classify "did not disclose" vs "could not be read" vs "not required to disclose", and the veracity rate is computed only on the cleanly readable required-discloser set, with the attrition table published (§3d discipline: the reproducibility of a text-derived rate is itself a claim).

**Method sketch.** Build the treated set (premises ∩ realised extents, both jurisdictions); assemble prior/post filings; LLM-scored physical-risk disclosure presence/specificity with human-validated subsample and measurement-uncertainty reporting; veracity rates with exact binomial intervals (the treated set is small — hundreds, not thousands; every null carries its MDE, §3f); post-event response event-time analysis; regime comparison. Released artefact: the annotated treated-set corpus index (citations to public filings, extents, and scores — no copyrighted text redistribution) and scoring code.

**Target ladder:** Global Environmental Change → Climate Policy → Ecological Economics.

**Impact.** Disclosure regimes are the single largest policy bet in climate finance, and the ISSB/CSRD/SEC fights are conducted entirely without evidence on whether mandatory disclosure actually flagged realised exposure in advance. A verified veracity rate — "X% of the firms that flooded under a mandatory regime had disclosed flood exposure, and disclosure improved only after the water arrived" — is a number regulators, standard-setters and the FT can all use, from open data, in two jurisdictions. It is the disclosure-side twin of GC-1's supervision verdict, and together they make the wave's thesis: the climate-financial-architecture's first generation can now be tested against reality, register by register.

**Honest risk.** The treated set may be small once materiality and readability filters bind, pushing the paper toward exact-inference territory where only large effects are detectable (reported honestly via MDE, but a referee may still find it thin); the German premises join is genuinely weaker than the UK's and may reduce the EU leg to a curated case-cohort; corpus assembly is the wave's largest manual cost; and the UK-6 seam must be actively managed so the two papers ship with disjoint claims.

---

## GC-6. The State as Climate Insurer: A Cross-Country Panel of Public Catastrophe Schemes and Realised Payouts

**Axis: physical risk / public finance · Tier 3 (opportunistic) · Identification risk: low (measurement)**

**Working title:** *"The State as Climate Insurer: Forty Years of Realised Payouts from Public Catastrophe Schemes in Six Countries"*

**The headline.** The climate "protection gap" debate runs on modelled losses (EIOPA/ECB dashboards) and closed commercial data (Munich Re, Swiss Re sigma — excluded). Yet the public catastrophe schemes themselves publish realised payout registers: Spain's Consorcio de Compensación de Seguros (event/province-level extraordinary-risk statistics), France's CatNat regime (CCR bilans + the GASPAR event register from GC-4), the US NFIP (open microdata), UK Flood Re (annual aggregates), and the Nordic pools (Norway's naturskade statistics; Denmark's storm council). Assembled once, these registers yield the first open cross-country panel of what states actually paid for climate damage, by peril and year — the realised counterpart to the modelled protection-gap literature, and the fiscal-exposure register the sovereign-climate-risk debate lacks.

**Research questions.** RQ1: Scheme-by-scheme, what are realised payout trends by peril 1980s-2026, premium income against payouts (loss ratios), and the implied state contingent exposure? RQ2: Is payout growth explained by exposure growth and inflation, or does a residual climate-signal trend survive normalisation (stated as measurement with pre-registered normalisers, not attribution)? RQ3: How do scheme designs (risk-reflective vs solidarity pricing) correlate with realised loss-ratio volatility and post-event premium responses — a six-scheme structured comparison.

**Lead data.** Spain CCS extraordinary-risk statistics (open publications — UNVERIFIED this session, Stage-0); France CCR public bilans (UNVERIFIED, Stage-0) + GASPAR (verified, via GC-4); NFIP (open, via GC-3); Flood Re annual reports (open); Norway/Denmark pool statistics (UNVERIFIED, Stage-0). EM-DAT is NOT a dependency (registration wall — documented below); the paper runs entirely on scheme registers.

**Nearest neighbours + delta.** EIOPA/ECB protection-gap dashboard and papers (modelled, not realised-payout; no scheme panel); the public-insurance-design literature (institutional, not quantified cross-country); Swiss Re sigma (closed). *Delta: open, realised, scheme-level, cross-country.* G3 sweep required.

**Attack, method, ladder, risk (compressed — Tier 3).** Abstract-carrying statistic: the normalised payout trend; confounds to attack first: exposure/inflation normalisation choices (pre-register the normaliser set) and scheme-rule changes masquerading as climate trends (an §3m rule-history census per scheme before any trend is read). Method: assemble, normalise, compare; release the panel as the artefact — this is deliberately a data-and-measurement paper whose citation value is the panel. Ladder: Climate Policy → Global Environmental Change. Risk: heterogeneous definitions may defeat comparability (in which case it becomes a documented-incomparability finding of modest value); some registers may be PDF-archaeology; it should run only as a low-priority complement, ideally sharing GC-3/GC-4 infrastructure.

---

## Walls and user-side unblocks (documented, no accounts created)

| Source | Status | Consequence |
|---|---|---|
| NGFS scenario bulk download (IIASA) | Download route public; whether a free IIASA account is required, and redistribution licence, UNVERIFIED | GC-2 Stage-0; possible user-side free-account action; artefact falls back to build recipe (UK-M2 pattern) |
| EM-DAT | Registration wall (free academic registration) | Not a dependency of any candidate; if ever wanted for GC-6 context, it is a user-side action |
| Climate Bonds Initiative full database | Partially closed (open aggregates, paywalled bond-level) | No candidate depends on it; transition-finance candidates were not proposed partly for this reason |
| CDP, Munich Re NatCat, First Street | Closed | Excluded by programme rule; no candidate touches them |
| ESAP (EU single access point for CSRD filings) | Not yet the corpus route; phase-in ongoing | GC-5's EU corpus uses national registers/issuer PDFs for the treated set; revisit when ESAP is live |
| fema.gov dataset pages | Blocked automated fetch in-session (HTTP 403); API is the route | GC-3 Stage-0 confirms schema via the OpenFEMA API endpoints, not the web pages |
| Bundesanzeiger/Unternehmensregister bulk terms | UNVERIFIED | GC-5 Stage-0; treated-set-only manual assembly is the fallback |

## Considered and not proposed (with reasons)

- **MDB climate-finance / Rio-marker audit** — Toetzke et al. (2022) already ML-audited Rio-marker overreporting; the aggregate MDB reports add no register a Q1 delta can stand on. Crowded.
- **Global carbon-price panel paper** — OECD effective carbon rates and the World Bank dashboard occupy the measurement space; a spread/cross-section framing is excluded-list territory. The dashboard serves GC-2 as a realisation source instead.
- **CSRD first-wave text census** — corpus fragmented until ESAP; Omnibus/stop-the-clock made the cohort a moving target; consultancy first-looks crowd the descriptive space. GC-5 uses CSRD filings only for its small treated set, where fragmentation is affordable.
- **A standalone "Fit-for-55 exercise backtest"** — window not elapsed; folded into GC-1's forward register instead.
- **Anything EM-DAT-led, CDP-led, or vendor-catastrophe-data-led** — walls, documented above.

## Dataset verification log (2026-07-23)

| Dataset | Access route | Status this session |
|---|---|---|
| ECB 2022 CST report + annexes | bankingsupervision.europa.eu (PDFs, 2022-07-08) | VERIFIED open; aggregate-only; 41-bank bottom-up module; 3-year short-term disorderly scenario confirmed |
| Fed pilot CSA summary (2024-05-09) | federalreserve.gov publications | VERIFIED open; aggregate, qualitative-heavy |
| BoC/OSFI pilot; APRA CVA publications | bankofcanada.ca / osfi-bsif.gc.ca / apra.gov.au | UNVERIFIED granularity — Stage-0 |
| NGFS "Not too late" (2022-09) | ngfs.net | VERIFIED (the nearest-neighbour self-comparison; same reference as UK-8's A11 narrowing) |
| NGFS scenario vintages | IIASA-hosted download | Route public; account/licence UNVERIFIED — Stage-0 |
| GASPAR / arrêtés CatNat | data.gouv.fr (multiple exports, per-declaration rows, 1982→) | VERIFIED open (Licence Ouverte) |
| SIRENE stock files (incl. closed establishments) | INSEE via data.gouv.fr, monthly | VERIFIED open (Etalab 2.0) |
| BODACC incl. procédures collectives | DILA API/datasets, data.gouv.fr | VERIFIED open (Licence Ouverte 2.0); parsed historical depth = Stage-0 |
| Banque de France WP #1022 (nearest neighbour, GC-4) | banque-france.fr | VERIFIED (Dec 2025; ex-ante digital-twin simulation — confirms delta) |
| Copernicus EMS rapid-mapping products (e.g. EMSR517) | mapping.emergency.copernicus.eu | VERIFIED activation archive public with downloadable products; bulk terms logged at Stage-0 |
| OpenFEMA NFIP Claims v2 / Policies v2 | OpenFEMA API/CSV, no registration | Access relayed by interrupted verifier (incl. `totalInsurancePremiumOfThePolicy`, `rateMethod` in Policies v2); fema.gov page blocked fetch (403); ALL field semantics to re-confirm at Stage-0 |
| Eurostat bankruptcy declarations by NACE; CEREP; OSB (CA); ASIC (AU) insolvency statistics | official portals | Known-open genre staples; exact tables enumerated at G1 |
| CCS (ES), CCR (FR), Flood Re, Nordic pools statistics | official publications | UNVERIFIED this session — GC-6 Stage-0 |

**Session caveat (recorded for G3 honesty):** the three dedicated verification sub-agents launched this session were interrupted before reporting; findings marked "relayed" above came through the coordinator from their partial transcripts, and every candidate's novelty sweep is therefore flagged as interrupted. The mandatory G3 topic-and-data-source nearest-neighbour search is not optional for this wave — it is the binding pre-build gate for GC-1 (ex-post exercise evaluations), GC-3 (actuarial venues), GC-4 (French-language literature), and GC-5 (accounting venues) in particular.
