# Next-Wave Energy Candidates — Deep-Research Scan, July 2026

**Prepared:** 20 July 2026 · **Agent:** F5-Energy deep-research pass
**Scope:** new Q1-publishable paper candidates in the energy sector (markets, networks, generation, flexibility, retail, heat), UK-first, public data only. Every lead dataset below was verified by live web check on 20 July 2026 (access status stated per dataset). Every candidate was novelty-scanned **by topic and data source, not title**, per programme lesson 3(b).
**Epistemic constraint honoured throughout:** the programme's proven meta-finding is that on public administrative data, *measurement results, validations/backtests, benchmark artefacts, and well-powered honest nulls* survive Q1 review; naive causal-identification claims die. Every design below is a measurement or a validation. None claims causal identification as its headline.
**Does not duplicate:** the 19 proposals in [RESEARCH-PROPOSALS.md](RESEARCH-PROPOSALS.md), the 15-paper [UK-FIRST-PORTFOLIO.md](UK-FIRST-PORTFOLIO.md), or anything on the "Deliberately excluded" list. Overlaps with existing infrastructure (Elexon series, EPC registers, Companies House/Gazette pipelines, LCCC) are exploited deliberately and flagged.

---

## Summary table

| # | Short title | Domain | Tier | ID risk | Lead data (status) | Primary target |
|---|---|---|---|---|---|---|
| E1 | The firmness audit (Capacity Market backtest) | Markets/adequacy | 1 | Low (validation) | CM Registers + Elexon per-BMU (open) | Energy Economics |
| E2 | The zombie queue (GB connections attrition) | Networks | 2 | Low (measurement) | TEC Register + REPD + CH accounts (open) | Energy Policy |
| E3 | Auditing the operator's forecasts | Forecasting | 1 | Low (measurement) | NESO historic forecast archives (open) | IJF |
| E4 | Did demand actually fall? (DFS validation) | Flexibility | 2 | Low-moderate (validation/null) | NESO DFS utilisation + demand outturn (open) | Energy Economics |
| E5 | Green on paper (REGO temporal-matching audit) | Retail/greenwashing | 2 | Low (measurement) | Ofgem REGO register + FMD + Elexon (open, friction) | Energy Policy |
| E6 | Who gets the grant? (heat pump subsidy incidence) | Heat | 1 | Low (measurement) | EPC register (on disk) + BUS stats (open) | Ecological Economics |
| E7 | The wrong shade of green (carbon signal audit) | Carbon signals | 3 | Moderate (data custody + crowding) | Carbon Intensity API + community archive (partial) | Applied Energy |

---

## E1. The Firmness Audit: Did the Capacity Market Buy the Availability It Paid For?

**Domain: markets/resource adequacy · Tier 1 · Identification risk: low (pure validation) · Flagship candidate of this wave**

**Working title:** *"Paying for Firmness: A Unit-Level Backtest of Capacity Market De-Rating Factors Against Realised Availability in Great Britain's Tightest Hours"*

**The gap.** Great Britain has spent roughly £1bn+/year procuring de-rated capacity since 2017, with de-rating factors set ex ante by technology class (storage duration classes, interconnector country factors, conventional classes). Whether contracted units were actually available at their de-rated level during the system's tightest hours has never been tested in the academic literature. The government's own 2023 Technopolis evaluation concludes the CM "broadly delivered" without a unit-level availability backtest; NESO is on record re-assessing "outdated" storage de-rating factors, and DESNZ published a fresh interconnector de-rating methodology in October 2025 — so the parameters are actively contested while nobody has published the realised-availability record. This is exactly the shape of the programme's proven wins (UK-8: backtest a supervisory projection against realised outcomes).

**Research questions.**
- RQ1: During the tightest de-rated-margin hours of 2017–2026 (defined ex ante from published LoLP/de-rated margin and Capacity Market Notices), what fraction of CM-contracted capacity was actually available (physical notifications, metered output, REMIT outages), by technology class?
- RQ2: How do realised technology-class availabilities compare with the de-rating factors used in the auctions that procured them — where is the CM over- or under-buying firmness (batteries after duration-class reform; interconnectors during continental scarcity coincidence; ageing CCGT/coal-era units)?
- RQ3: What does the realised record imply for the reliability standard's translation into procurement volumes, and for the current de-rating reviews?

**Lead datasets (all verified 20 July 2026).**
- **Capacity Market Registers** — EMR Delivery Body / NESO Data Portal: four CSVs (Component, CMU, plus change-history versions), weekly updates, full agreement-level record of every auction since T-4 2014. **Open download.** (emrdeliverybody.nationalenergyso.com; NESO Data Portal.)
- **Elexon Insights Solution** — B1610 actual generation per BMU, physical notifications, MEL/MIL, bid-offer acceptances, LoLP and de-rated margin per settlement period, REMIT outage messages. **Open, free API under the BMRS Open Data Licence**; ~18 months online plus published-time backfill endpoints for archive reconstruction (programme already holds Elexon-derived series).
- **Capacity Market Notices** — issued under the CM Rules, published via Elexon/NESO. **Open**; archive depth to be confirmed at Stage 0 (fallback: define stress hours directly from LoLP/de-rated margin, which is fully archival).

**Nearest neighbours and the delta.**
1. Grubb & Newbery (2018, *The Energy Journal*) — EMR lessons including CM auction outcomes; no availability backtest.
2. Technopolis for DESNZ (2023, grey) — official CM evaluation; process- and outcome-level, explicitly no unit-level realised-availability confrontation.
3. NESO de-rating consultations and Modo Energy technical-availability notes (grey, commercial) — a Modo figure of ~91% battery technical availability exists behind a paywall; no peer-reviewed, reproducible, all-technology measurement exists.
**Delta:** first academic, unit-level, all-technology backtest of the CM's central procurement parameter against realised behaviour, on fully open data. The CM-register-to-BMU mapping effort is the moat (CMU components list BMU identifiers; the join is documented but nobody has assembled it at scale).

**Method sketch (measurement-first).** Assemble the CMU-to-BMU crosswalk from the component register; define the stress-hour set ex ante by published de-rated margin percentile and by CMN issuance (both open, both pre-registered choices); compute per-unit availability = min(declared MEL, metered capability) relative to de-rated obligation in those hours; aggregate by technology class with bootstrap CIs; compare against the de-rating factor vector used in each delivery year's auction. Honest-null machinery: if realised availability matches de-rating everywhere, that is a publishable validation of an actively contested parameter set (the UK-8 template); report MDEs per class. No causal claim anywhere — the paper measures a procurement parameter against outturn.

**Target ladder:** Energy Economics → The Energy Journal → Energy Policy. (A short sharp battery-class-only result could go to a letters outlet first.)

**Tier/risk:** Tier 1 — data fully open, infrastructure (Elexon pipelines) partly on disk; identification risk low.

**Stage 0 checks before any build (lesson 3a):** (i) confirm the CMU-component register's BMU identifiers populate at usable coverage for pre-2020 delivery years; (ii) confirm CMN archive depth or commit to the LoLP-margin definition of stress hours; (iii) confirm B1610 backfill reaches 2017.

**Why it wins:** an actively contested, billion-pound-a-year parameter with no incumbent academic measurement; referees can verify the "first backtest" claim quickly; the same validation grammar as UK-8, which survived review.

---

## E2. The Zombie Queue: Attrition, Duration, and Developer Credit in the GB Connections Queue

**Domain: networks · Tier 2 (reuses Companies House/Gazette infrastructure) · Identification risk: low (measurement + descriptive survival)**

**Working title:** *"The Zombie Queue: Measuring Attrition, Duration, and Developer Balance Sheets in Great Britain's Grid Connections Pipeline"*

**The gap.** The US interconnection queue now has a serious empirical literature (Johnston, Liu & Yang; Rand et al.); Great Britain — whose queue grew past 700 GW, prompted the 2025 "Gate 2" connections reform, and is repeatedly blamed for delaying decarbonisation — has **no academic quantification of queue attrition, duration, or the characteristics of projects that die**. The web scan found no academic study using REPD or the TEC Register for survival/attrition analysis. Uniquely to GB, the developer population can be joined to open accounts (Companies House iXBRL) and insolvency events (Gazette), so the queue can be characterised on a margin no US study can touch: the financial substance behind queue positions ("zombie" speculative entries vs capitalised projects).

**Research questions.**
- RQ1: What are the attrition and progression rates of GB generation/storage projects, by technology, size, region and vintage — through planning (REPD, 20+ years of status histories) and through the transmission queue (TEC Register snapshots, incl. the post-Nov-2025 Gate 1/Gate 2 classification)?
- RQ2: How much queue capacity sits with entities that have negligible balance-sheet substance (micro-entity accounts, no employees, recent incorporation, common directors across many entries), and did the 2025 Gate 2 reform's milestone requirements shift the composition?
- RQ3: Does financial substance at queue entry predict progression (a predictive measurement, not a causal claim), and what does the answer imply for milestone-based queue management?

**Lead datasets (all verified 20 July 2026).**
- **REPD quarterly extract** — DESNZ, open CSV on gov.uk, latest January 2026 (Q4); historic quarterly extracts downloadable, giving status-transition histories (application → consent → construction → operational/abandoned/refused) with dates. **Open download.**
- **TEC Register** — NESO Data Portal, updated twice weekly; dated snapshots exist on the portal (e.g. 14 Mar 2025, 22 Jul 2025) and a "Gate" column since 21 Nov 2025. **Open** (portal account at most). Historic depth beyond portal snapshots recoverable via Wayback captures — to be confirmed at Stage 0.
- **Companies House accounts + Gazette insolvency notices** — programme infrastructure already on disk (iXBRL parsing, Gazette pipelines, monthly CH snapshots since July 2026).

**Nearest neighbours and the delta.**
1. Johnston, Liu & Yang (NBER WP 31946) — US interconnection queue empirics + dynamic structural model; withdrawal driven by costs and delay.
2. Rand et al. (2024, *Joule*, "Grid connection barriers to renewable energy deployment in the United States") — documents rising US withdrawal rates, timelines, costs (LBNL "Queued Up" lineage).
3. UK grey literature — NESO connections-reform papers, Regen/Cornwall Insight commentary; descriptive, not peer-reviewed, no developer-financials margin.
**Delta:** first GB measurement; institutional contrast with the US cluster-study regime (GB's bilateral milestone queue is the policy-relevant alternative); and the developer-credit margin (queue position × filed accounts × insolvency events) exists nowhere in the world literature because only the UK publishes the accounts.

**Method sketch (measurement-first).** REPD status-history panel from stacked quarterly extracts (attrition/duration by Kaplan-Meier and discrete-time hazard, descriptive); TEC snapshot diffing for queue exits and capacity re-ratings; name/address/company-number matching of developers to CH (reusing UK-1a's matching discipline **and its registered-office concentration filter** — the SPV-heavy population is exactly where the UK-1a artefact bites, and citing it is both protection and a programme-coherence link); balance-sheet substance taxonomy; predictive gradient reported with calibration, not causal language. The 2025 Gate 2 reform is treated as a descriptive regime marker, not a DiD treatment (lesson 3a: no pre-trend graveyard).

**Target ladder:** Energy Policy → Energy Economics → Utilities Policy. (A Nature Energy analysis-format long shot exists if the headline attrition number is striking.)

**Tier/risk:** Tier 2 — two fresh open datasets plus heavy reuse of the CH/Gazette moat; identification risk low.

**Stage 0 checks:** (i) count usable historic REPD extracts and confirm status-date fields are consistent across vintages; (ii) enumerate recoverable TEC snapshots (portal + Wayback) and confirm project-name join keys to REPD are workable; (iii) sample-match 100 queue entries to CH to estimate match rates before committing.

**Why it wins:** a policy question with ministerial salience (connections reform is live), a US literature that proves the genre publishes well, a GB gap verified as empty, and a credit margin only this programme's infrastructure can add.

---

## E3. Auditing the Operator's Forecasts: Eight Years of NESO Day-Ahead Wind, Solar and Demand Forecasts vs Outturn

**Domain: forecasting · Tier 1 · Identification risk: low (forecast evaluation)**

**Working title:** *"Auditing the System Operator: The Accuracy, Drift, and Economic Cost of NESO's Published Day-Ahead Forecasts, 2018–2026"*

**The gap.** NESO publishes its own historic day-ahead wind forecasts (2018→present, national and BMU level), historic day-ahead demand forecasts, and embedded wind/solar forecasts as open datasets — an audit trail almost no system operator provides — yet no independent academic evaluation of this operational record exists. The one GB academic treatment (*Utilities Policy* 2020, "Accuracy of wind energy forecasts in Great Britain and prospects for improvement") predates the offshore build-out, the storm cluster of 2021–24, the solar surge, and the archive itself at scale. Forecast-evaluation papers with proper scoring, formal comparison tests and an economic translation are IJF's bread and butter; an audit of the actual operator's record on fully open data is a clean, reproducible instance the literature lacks.

**Research questions.**
- RQ1: What are the error characteristics (bias, MAE/RMSE by horizon, tail behaviour during named storms and high-ramp events) of NESO's day-ahead wind, embedded solar, and demand forecasts, 2018–2026, and have they improved as the fleet grew (skill drift)?
- RQ2: Can simple open-data benchmarks (persistence-augmented statistical models, off-the-shelf gradient boosting on public weather data) match or beat the published operational forecasts out of sample, and where (Diebold-Mariano, conditional on regime)?
- RQ3: What did forecast error cost — translating errors into imbalance-price exposure and balancing actions (Elexon system prices, NIV) — and how is that cost distributed across calm vs storm regimes?

**Lead datasets (all verified 20 July 2026).**
- **NESO Historic Day Ahead Wind Forecasts** — all forecasts 2018→present, national + BMU, open CSV/API on the NESO Data Portal. **Open download.**
- **NESO Historic Day Ahead Demand Forecasts; Embedded Wind and Solar Forecasts** — same portal, open.
- **Outturns** — Elexon B1610 per-BMU metered volumes, FUELINST/fuel-mix, system prices and NIV (open API, on-disk programme infrastructure); **PV_Live** (Sheffield Solar) for embedded solar outturn, open API.

**Nearest neighbours and the delta.**
1. *Utilities Policy* (2020), "Accuracy of wind energy forecasts in Great Britain and prospects for improvement" — closest GB antecedent; pre-archive, national-only, no economic translation.
2. Published evaluations of ENTSO-E transparency-platform renewable forecasts (several 2019–2024, EU-focused) — same genre, different operator, no BMU resolution.
3. Turing Institute / Smith Institute collaborations with ESO on forecast improvement (grey) — internal, not independent audits.
**Delta:** first independent, full-archive, unit-level audit of a major SO's published operational forecasts; adds skill-drift-through-time and storm-regime diagnostics; adds the imbalance-cost translation; ships a fully open pipeline (the reproducibility moat).

**Method sketch (measurement-first).** Standard rigorous forecast evaluation: proper scores, DM and Giacomini-White tests with regime conditioning, Murphy-diagram decompositions, MCS (model confidence set) over benchmark families; storm-episode case panel (Arwen, Eunice, Babet, Henk, Éowyn); curtailment-aware outturn handling for wind (BOALF-flagged curtailed periods treated explicitly — reuses Elexon infrastructure); economic loss via ex-post imbalance prices. All measurement; no causal claims. The "can the public beat the operator" framing is a benchmark exercise, reported with honest multiple-testing control.

**Target ladder:** International Journal of Forecasting → Applied Energy → Wind Energy (or Solar Energy for a solar-led variant).

**Tier/risk:** Tier 1 — all data open, heavy reuse of on-disk Elexon series; risk low. The one framing risk (IJF wants methodological substance, not only an audit) is met by the regime-conditional evaluation machinery and the benchmark-family design.

**Stage 0 checks:** (i) confirm the wind-forecast archive's BMU coverage and vintage consistency (schema changes across 2018–2026); (ii) confirm demand-forecast archive granularity (settlement-period vs cardinal points); (iii) verify PV_Live back-history alignment with NESO embedded-solar definitions.

**Why it wins:** unique open archive + proven publication genre + policy hook (NESO's forecasting record is under scrutiny as balancing costs rise), and it builds the weather/forecast infrastructure that E1 and E4 also use.

---

## E4. Did Demand Actually Fall? An Independent Validation of the Demand Flexibility Service

**Domain: flexibility/demand response · Tier 2 · Identification risk: low-moderate (validation with honest-null machinery)**

**Working title:** *"Did Demand Actually Fall? Validating Great Britain's Demand Flexibility Service Against System-Level Outturn, 2022–2026"*

**The gap.** The DFS — Britain's first mass-market demand-response product, four winters of events (2022/23 through 2025/26), millions of enrolled households — settles against **provider-constructed baselines** (P376/elective half-hourly machinery with in-day adjustment). Baseline inflation in demand response is a documented pathology (the ENA's own 2020 baselining assessment flags it; US ERCOT/PJM literatures document gaming), and academic work on the DFS specifically is qualitative only (25-household diary study in *Energy Efficiency* 2024; governance papers). **No independent quantitative validation of the credited volumes exists.** NESO publishes per-event utilisation reports (accepted/rejected bids, delivered volumes, GSP breakdown) and, separately, national demand outturn and forecasts — which makes an aggregate confrontation computable from open data: were the credited MW visible in actual system demand?

**Research questions.**
- RQ1: Are credited DFS reductions detectable in system-level demand outturn during event windows, conditioning on weather, calendar and the demand forecast issued before event notice — and what is the detectable-effect floor (MDE) of this design?
- RQ2: Do provider-level credited volumes (utilisation reports) exhibit the statistical signatures of baseline inflation (pre-event consumption run-ups visible in GSP-level profiles, in-day-adjustment exploitation, systematic differences between test and live events)?
- RQ3: What do the answers imply for the settlement design of NESO's successor flexibility products and for the cost-effectiveness accounting of paying ~£3,000/MWh in early events?

**Lead datasets (all verified 20 July 2026).**
- **NESO DFS Utilisation Reports** — 2022/23, 2023/24 and archive 2025/26 datasets on the NESO Data Portal: accepted/rejected bids per event and provider, GSP breakdown, delivered-volume summaries updated after settlement. **Open CSV/API.**
- **NESO demand outturn and forecasts** — INDO/ITSDO outturn, day-ahead demand forecast archives (see E3), National Demand. **Open.**
- **Met Office HadUK / open station data** for weather adjustment. **Open.**

**Nearest neighbours and the delta.**
1. *Energy Efficiency* (2024), "Domesticating energy flexibility: learning from GB's 2022–23 DFS" — qualitative, 25 participants.
2. Crawley et al., "Demand response beyond the numbers" (UCL) — critical reappraisal of baseline-derived response in two earlier GB trials; the conceptual ancestor, pre-DFS.
3. ENA Open Networks baselining assessment (2020, grey) + NESO's own DFS evaluation documents — self-evaluation, not independent.
**Delta:** first independent, quantitative, national-scale validation of the DFS's credited volumes against outturn; first baseline-inflation forensics on the published per-event record. Same validation grammar as UK-8.

**Method sketch (measurement-first, honest-null-ready).** Event-window analysis of demand outturn against counterfactuals built only from information available pre-notice (the forecast itself, plus weather/calendar matching of non-event days); report the credited-vs-detected wedge with CIs; **mandatory MDE arithmetic per programme lesson 3(f)** — if credited volumes (hundreds of MW) sit below the design's detection floor against demand noise (~GW scale), the honest headline is the quantified detection floor plus the forensic RQ2 evidence, which is itself publishable (the UK-11 template: what open data can and cannot see). GSP-level profiles from the utilisation reports give the within-provider forensics margin that does not depend on system-noise detection.

**Target ladder:** Energy Economics → Applied Energy → Energy Policy.

**Tier/risk:** Tier 2 — data open and small; the risk is not identification but *power*, and the design confronts that honestly from day one; low-moderate overall.

**Stage 0 checks:** (i) confirm per-event delivered-volume fields are populated for all four winters (the 2022/23 schema differs); (ii) compute the demand-noise floor for a typical event window before committing to RQ1's framing; (iii) confirm GSP-level granularity survives in the archive files.

**Why it wins:** a nationally salient programme (the "£3,000/MWh to skip dinner" era) with zero independent quantitative validation, open per-event data nobody has analysed, and a design that wins whether the answer is "verified", "inflated", or "undetectable — and here is the detection floor".

---

## E5. Green on Paper: A Supplier-Level Audit of REGO-Backed "100% Renewable" Claims Against Hourly System Reality

**Domain: retail/greenwashing · Tier 2 · Identification risk: low (measurement) · P1-adjacent (misreporting theme)**

**Working title:** *"Green on Paper, Grey at Night: Temporal Matching and the Information Content of Britain's Renewable Electricity Claims"*

**The gap.** Every GB supplier discloses an annual fuel mix (Fuel Mix Disclosure, DESNZ data table) and can label tariffs "100% renewable" via annually-matched REGO certificates costing pounds per customer. The temporal-matching critique (annual certificates hide the hourly gap between green claims and grey consumption) has a 2025 accounting-principles paper and a 24/7 CFE modelling literature — but **no empirical, supplier-level audit of the GB market exists**: nobody has measured, supplier by supplier, how far each "100% renewable" portfolio's generation profile actually is from its customers' consumption profile, half-hour by half-hour. The data exists: Ofgem's REGO/Renewable Electricity Register public reports identify accredited stations and redemptions per supplier; station technology + BM-registered output (Elexon) or technology profiles (PV_Live, NESO wind) give generation timing; settlement profile classes give demand timing. The parsing friction of the Ofgem register (SharePoint-published public reports, twice-weekly, awkward formats) is precisely the kind of moat the programme exploits.

**Research questions.**
- RQ1: For each GB supplier's disclosed renewable portfolio, what is the half-hourly matching score (fraction of claimed-green consumption actually coincident with the portfolio's generation), and how heterogeneous is it across suppliers making identical "100%" claims?
- RQ2: How much of the market's claimed renewable supply relies on unbundled REGOs vs own/contracted generation, and how has the mix shifted 2018–2026 as REGO prices moved from pence to pounds?
- RQ3: What would quarterly or hourly matching requirements (the direction of EU/US debate) do to the distribution of claimable percentages — who survives an hourly standard?

**Lead datasets (verified 20 July 2026).**
- **Ofgem Renewable Electricity Register public reports** (successor to the Renewables & CHP Register since 14 May 2025) — accredited stations, REGO issuance by station, transfers and redemption by supplier per compliance period. **Open, with friction** (public reports published twice weekly to a SharePoint; access instructions via Ofgem email; historic R&CHP reports downloadable). The friction is the moat.
- **Fuel Mix Disclosure data tables** — DESNZ, annual per-supplier disclosure, gov.uk collection. **Open download.**
- **Generation timing** — Elexon B1610 for BM-registered stations (open API, on disk); PV_Live and NESO embedded/historic wind series for technology profiles (open).

**Nearest neighbours and the delta.**
1. Scholta & Blaschke (2025), "Temporal matching as an accounting principle for green electricity claims" — the accounting-principle argument, no GB supplier-level empirics.
2. Riepin & Brown and the 24/7 CFE literature (2023–25) — system modelling of hourly matching costs, prospective not auditing.
3. GB grey/legal commentary on REGO greenwashing (Pinsent Masons; Good Energy; consumer-group analyses) — assertion-level, no measurement.
**Delta:** first empirical supplier-level temporal-matching audit of an entire national retail market, on open registry data; converts a rhetorical greenwashing debate into a measured, ranked, reproducible statistic. Coheres with the programme's misreporting/divergence pillar (proposal #14's disclosed-vs-independent theme, in an energy-retail key).

**Method sketch (measurement-first).** Build the supplier→station REGO redemption map per compliance year; assign each station a half-hourly generation profile (metered where BM-registered; technology-profile-scaled elsewhere, with the approximation's error bounded explicitly — the measurement-uncertainty reporting is a stated contribution, per the programme's house discipline); construct supplier demand profiles from settlement profile classes and disclosed volumes; compute matching scores under annual/quarterly/hourly standards. Rank, bound, publish the artefact (supplier-year matching-score table + open pipeline). No behavioural or causal claim; the paper measures the information content of a disclosure regime.

**Target ladder:** Energy Policy → Ecological Economics → Energy Economics. (Nature Energy analysis-format long shot if the headline distribution is stark.)

**Tier/risk:** Tier 2 — registry parsing effort is real; identification risk low.

**Stage 0 checks:** (i) obtain the RER public-report access path and confirm redemption-by-supplier granularity for at least five compliance years; (ii) confirm station-level REGO issuance can be joined to BMU identifiers for the metered subset (name/capacity/technology matching — reuse UK-1a matching discipline); (iii) bound the embedded-generation profile approximation on the metered subset first.

**Why it wins:** a live consumer-protection and policy controversy (Ofgem and DESNZ have both signalled REGO-regime review), an untouched national dataset, a ranked headline artefact journalists and regulators will cite, and full methodological honesty about approximation error.

---

## E6. Who Gets the Grant? The Incidence of Britain's Heat Pump Subsidies at Property Level

**Domain: heat/distributional · Tier 1 (EPC registers already on disk) · Identification risk: low (measurement) · Pillar P3 coherence**

**Working title:** *"Who Gets the Grant? A Census-Scale Measurement of Heat Pump Diffusion and Subsidy Incidence from 24 Million Energy Certificates"*

**The gap.** The Boiler Upgrade Scheme pays £7,500 per air-source heat pump with no income test; DESNZ publishes monthly official statistics (voucher applications, redemptions, LA breakdowns) and the government has said distributional monitoring will come from a commissioned evaluation — i.e. it does not exist publicly. Nesta's grey analyses show uptake skews to average-priced rural properties; one adjacent academic paper (2024, open access) models heat pumps as a crisis intervention. **No census-scale, property-level measurement of who actually gets subsidised heat pumps exists** — yet the EPC register (on disk, 23.5M domestic certificates with UPRN, tenure, floor area, heat source, and certificate-update lodgements) records heat pump installations as new lodgements, joinable to IMD deprivation, Land Registry prices, and off-gas status. The programme already solved the EPC-at-scale problem (71-second streaming aggregate); this paper is largely a new query against owned infrastructure.

**Research questions.**
- RQ1: What is the property-level profile of GB heat pump adoption 2008–2026 (EPC-lodgement census): deprivation decile, property value, tenure, off-gas status, prior EPC band, archetype — and how has the profile shifted across subsidy regimes (RHI → BUS)?
- RQ2: What fraction of the diffusion is subsidy-visible (BUS/RHI volumes vs EPC-observed installs — a coverage validation of the official statistics in both directions), and where do unsubsidised installs concentrate?
- RQ3: What is the implied incidence of BUS spending across the property-value and deprivation distributions (regressivity measurement), and how does it compare with ECO's targeting gradient (r = 0.70 against deprivation, from UK-11)?

**Lead datasets (verified 20 July 2026).**
- **EPC registers** — full domestic + non-domestic, **on disk** (programme infrastructure); heat-source fields and lodgement dates identify installs.
- **Boiler Upgrade Scheme official statistics** — DESNZ monthly Excel releases (official statistics since Feb 2025), LA-level breakdowns, gov.uk collection. **Open download.**
- **MCS Data Dashboard** — open aggregate visualisations (MID microdata not open; used for cross-validation only). **Open (aggregates).**
- **IMD (LSOA), Land Registry Price Paid, Xoserve/DESNZ off-gas postcodes** — all open, all already used by the programme.

**Nearest neighbours and the delta.**
1. "Evaluating the social benefits and network costs of heat pumps as an energy crisis intervention" (2024, open access) — modelling exercise, not an adoption census.
2. Nesta BUS analyses ("One year in…", grey) — descriptive LA-level correlations with house prices/wages; not peer-reviewed, not property-level.
3. Meles & Ryan (2022) and the European heat-pump-adoption literature — survey/regional data, other countries.
**Delta:** first census-scale property-level measurement of GB heat pump diffusion and the first subsidy-incidence quantification; doubles as an independent coverage validation of the official statistics (the validation grammar again). The EPC-lodgement-as-install-detector methodology, with its false-positive/false-negative bounds, is itself a documented measurement contribution (and must cite NEED's existing EPC linkages carefully per lesson: claim openness and property-level coverage, never first linkage).

**Method sketch (measurement-first).** Identify heat-pump lodgements in the certificate-update stream (main-heat description + heat-source fields; validate the detector against BUS LA-month counts); join UPRN → LSOA IMD, price paid, off-gas; compute adoption rates per 1,000 dwellings by decile/value band with CIs; concentration curves and Kakwani-style incidence indices for BUS-era installs; regime-split (RHI vs BUS vs unsubsidised). Descriptive incidence measurement; no causal claims about what the subsidy caused — the paper measures where the money landed.

**Target ladder:** Ecological Economics → Energy Policy → Energy Economics.

**Tier/risk:** Tier 1 — lead dataset on disk, remaining data open; identification risk low. One novelty watch-item: the commissioned DESNZ BUS evaluation could land during drafting; mitigation is speed plus the property-level census margin no evaluation contractor publishes openly.

**Stage 0 checks:** (i) validate the EPC heat-pump detector against BUS LA-month totals on three LAs before scaling; (ii) confirm heat-source field consistency across EPC schema vintages (RdSAP changes); (iii) check the Scottish register's field compatibility if GB-wide framing is claimed.

**Why it wins:** cheapest build in this wave (owned data), a distributional question with immediate policy demand (Warm Homes Plan, levy-rebalancing debate), and the UK-11 targeting result gives it a ready-made comparison axis inside the thesis narrative.

---

## E7. The Wrong Shade of Green: Auditing the Carbon Intensity Signal That Steers Britain's Flexible Demand

**Domain: carbon signals/digital infrastructure · Tier 3 (data custody gap) · Identification risk: moderate (crowding + archive dependence)**

**Working title:** *"The Wrong Shade of Green? Forecast Reliability and Decision Regret in the Carbon Signal Steering Britain's Flexible Demand"*

**The gap.** The NESO/Oxford Carbon Intensity API is the operational green signal behind smart-charging apps, "green" EV tariffs, and consumer devices. Its forecasts are overwritten, not archived: NESO publishes no historic forecast record and no accuracy statistics. A community GitHub project (nmpowell/carbon-intensity-forecast-tracking) has scraped and archived the forecasts twice-hourly since ~2023 (~90% capture, national + regional, SQLite in-repo). Meanwhile the *marginal vs average* emissions critique is academically active (RSER 2025 evaluation rubric; Nature Communications 2025 on cascading marginal signals) — but **no academic audit of the specific operational GB signal exists**: neither its forecast accuracy at the horizons devices act on, nor the ex-post "decision regret" of load-shifting on its advice (how often the signal moved load into half-hours that turned out dirtier, on the API's own actuals — and how often average-intensity advice pointed the opposite way from a marginal signal).

**Research questions.**
- RQ1: How accurate is the Carbon Intensity API forecast at the horizons that matter for automated devices (0–48h, national and regional), and does accuracy degrade exactly when the signal is most valuable (high-variance, high-wind days)?
- RQ2: What is the realised decision regret of following the signal (simple threshold and optimal-window strategies) computed against ex-post actuals — in gCO2/kWh and in fraction-of-benefit-lost terms?
- RQ3: How large is the wedge between the API's average-intensity guidance and marginal-emissions guidance for the same half-hours, and for which decisions does the sign flip?

**Lead datasets (verified 20 July 2026).**
- **Carbon Intensity API** — actuals fully retrievable (open API, two-week windows, loopable); **forecast history NOT officially archived** (verified: NGESO releases no historic forecasts or accuracy figures).
- **Community forecast archive** — nmpowell GitHub: twice-hourly scrapes since ~2023, national + regional, 48h horizons, SQLite committed in-repo, ~90% capture. **Open, but community-custodied** (provenance must be documented; gaps kept as gaps).
- **Own forward capture** — start immediately (a cron mirroring the CH-snapshot lesson: every month without capture is unrecoverable). Elexon fuel-mix/interconnector data (open, on disk) for the marginal-wedge computation.

**Nearest neighbours and the delta.**
1. RSER (2025), "Towards objective evaluation of the accuracy of marginal emissions factors" — evaluation methodology for MEF models; not an audit of the GB operational signal.
2. Nature Communications (2025), "Cascading marginal emissions signals for green charging" — prospective signal design; not a reliability audit.
3. nmpowell forecast-tracking project (grey, GitHub) — the data custodian and a descriptive accuracy dashboard; not peer-reviewed, no decision-regret or marginal-wedge analysis.
**Delta:** first academic reliability-and-consequences audit of the signal real devices actually follow, with the decision-regret framing (forecast error translated into the metric users care about). The crowding risk from the active MEF literature is real and is why this is Tier 3.

**Method sketch (measurement-first).** Forecast-evaluation battery (per-horizon scores, regional vs national, conditional on wind share and demand); strategy simulation (charge-now vs follow-signal vs perfect-foresight) scored on ex-post actuals; marginal-wedge computed from Elexon-based marginal-unit inference with the RSER 2025 rubric's caveats adopted explicitly (marginal ground truth is unobservable; report bounds, not points). All measurement; the paper audits a public signal, it does not claim behavioural effects.

**Target ladder:** Applied Energy → Energy Policy → Energy Economics.

**Tier/risk:** Tier 3 — the forecast archive is community-held (provenance work required, coverage starts ~2023) and the MEF corner is crowding; identification risk moderate for those reasons, not for causal ones.

**Stage 0 checks:** (i) clone and audit the community archive's actual coverage/gaps before any claim of usability; (ii) **start an own forecast-capture cron now regardless of go/no-go** (zero-cost option value; the CH-snapshot lesson); (iii) re-scan the MEF/24-7 literature for a GB operational-signal audit immediately before commitment.

**Why it wins (if it wins):** consumer-facing salience (millions of devices follow this number), a data-custody story the programme is uniquely disciplined to handle honestly, and a headline (regret in gCO2/kWh) nobody has computed. If the Stage 0 re-scan finds the space taken, the capture cron still banks a future paper.

---

## Considered and rejected in this scan (do not resurrect without new facts)

- **Battery revenue stacking / Balancing Mechanism skip rates** — killed by novelty scan: *Journal of Energy Storage* (April 2026), "Balancing with batteries: the impact of revenue stacking and skip rates on battery energy storage profitability in Great Britain", plus dense Modo Energy commercial coverage and a live NESO reform workstream. The open-artefact delta left is too thin for Q1.
- **EV public-charging equity (NCR/DfT data)** — the equity-of-provision corner already has 2023–25 papers; the genuinely open question (utilisation) has no public data (Zap-Map/CPO telemetry is proprietary). Fails the public-data test on its best margin.
- **Wind curtailment / constraint-cost incidence** — academically occupied (Joos & Staffell 2018 and successors) and heavily worked by grey literature (Carbon Tracker, Octopus campaigns); the residual micro-angle (CfD vs ROC bidding behaviour under negative prices) partially overlaps UK-7's territory and is parked there.
- **Post-Brexit interconnector trading inefficiency** — owned by Guo & Newbery (2021 and follow-ups); no defensible delta from public data.
- **REMA zonal-pricing counterfactual reconstruction** — the July 2025 reformed-national-pricing decision makes it topical, but the counterfactual rests on contested consultancy-grade modelling assumptions (FTI vs LCP Delta disagree by billions); exactly the false-precision genre the programme's epistemics reject.

## Cross-wave infrastructure notes

- E1, E3 and E4 share the Elexon/NESO archive layer (already partly on disk); build once.
- E2 reuses the Companies House/Gazette moat and **must** apply UK-1a's registered-office concentration filter to its SPV population.
- E6 runs almost entirely on owned EPC infrastructure and the 71-second streaming-aggregate pattern.
- E7's capture cron should start now regardless of paper go/no-go (the CH-snapshot lesson: months without capture are unrecoverable).
- Every candidate carries named Stage 0 checks per programme lesson 3(a): no build before the design is confirmed to exist in the files on disk.
