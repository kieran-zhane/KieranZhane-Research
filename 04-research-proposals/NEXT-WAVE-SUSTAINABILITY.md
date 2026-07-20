# Next-Wave Sustainability Candidates — 6 New Q1-Target Papers

**Prepared:** 20 July 2026 · **Scope:** the sustainability sector (climate disclosure, ESG/green finance, adaptation & physical risk, just transition & distributional outcomes, circular economy, nature/biodiversity finance) · UK-first · public data only.
**Standard:** same bar as [RESEARCH-PROPOSALS.md](RESEARCH-PROPOSALS.md) and [UK-FIRST-PORTFOLIO.md](UK-FIRST-PORTFOLIO.md) — a named gap, research questions, a public-data approach with stated identification, a lead-dataset verification, a topic-and-data-source novelty scan, and a Q1 ladder.
**Non-duplication check passed:** none of the six overlap the 19 international proposals or the 15 UK papers. The nearest neighbours inside the programme are noted per candidate. Excluded-list respected: no carbon-intensity-spread cross-section, no greenium estimate, no ESG+ML distress on toy data, no ToS-grey scrapes (every lead dataset below is official open data).

Two standing programme learnings are applied throughout: **check identification against the file that exists before building** (PROGRAMME-REPORT §3a), and **run the novelty check by topic and data source, not by title** (§3b). Where a candidate carries the Companies House dissolved-firm constraint (§6), it is flagged and routed through the forward-accruing snapshot already running.

---

## Portfolio at a glance

| # | Short title | Sub-sector | Tier | Identification risk | Primary target | Lead dataset (verified open) |
|---|---|---|---|---|---|---|
| SUS-1 | The first two years of the statutory biodiversity market | Nature/biodiversity finance | 1 | low (measurement-led) | Nature Sustainability / Global Environmental Change | Biodiversity Gain Sites Register |
| SUS-2 | Stranded liabilities: decommissioning provisions vs operator solvency | Just transition / financial stability | 1–2 | moderate | Energy Policy / J. Financial Stability | NSTA open field/operator data × Companies House accounts |
| SUS-3 | Who lives downstream of the spills | Distributional / environmental justice | 2 | low-moderate | Global Environmental Change / Ecological Economics | EA Event Duration Monitoring (storm overflows) |
| SUS-4 | Does adaptation money reach the exposed and the poor? | Adaptation / distributional | 2 | moderate (crowding) | Climate Policy / Global Environmental Change | EA FCERM capital programme (scheme-level) |
| SUS-5 | Same budget, greener label? Sovereign green-gilt additionality | Green finance | 2–3 | moderate | Climate Policy / J. Cleaner Production | DMO/HMT Green Financing Allocation Reports |
| SUS-6 | The post-Brexit carbon-cost wedge | Carbon markets / disclosure | 3 | moderate-high (crowding) | Energy Economics / Energy Policy | UK ETS Registry public reports × EU ETS/EUTL |

Tier 1 = start-here candidates with the cleanest gap-to-data fit · Tier 2 = core pipeline · Tier 3 = opportunistic, execute if a sharper identification handle appears.

---

## SUS-1. The First Two Years of the Statutory Biodiversity Market

**Sub-sector: nature/biodiversity finance · Tier 1 · Identification risk: low (measurement/market-structure led) · Flagship of the new wave**

**Working title:** *"Compensation on the Ground: An Ex-Post Audit of England's Biodiversity Net Gain Market, February 2024–2026"*

**The gap.** Mandatory Biodiversity Net Gain (BNG) became law for major developments in England in **February 2024**: every qualifying development must deliver a 10% net gain, and off-site delivery is recorded in a public **Biodiversity Gain Sites Register**. The entire published literature on BNG spatial outcomes and distributional consequences is **ex-ante simulation and impact-assessment modelling** (zu Ermgassen et al.; Exeter LEEP; Oxford Leverhulme Centre) written *before* the statutory market existed and *before* any register was populated. Nobody has yet audited the **realised** market: where gain sites actually are, what habitats are actually being banked against what is being lost, how concentrated supply is, and whether the spatial pattern matches or contradicts the pre-regime warnings. The register is new, open, and daily-updated — a first-mover window that closes as soon as the first empirical audit appears.

**Research questions.**
- RQ1: What is the realised spatial relationship between where development destroys habitat (planning-permission locations) and where compensating units are registered — is there systematic displacement of nature away from the developing (often more nature-deprived, more urban) areas, as the ex-ante modelling warned?
- RQ2: How concentrated is the supply side (Herfindahl on landowners/habitat banks; share of units from a handful of large brokers), and does concentration predict unit pricing where price is observable?
- RQ3: What is the habitat-type "trade" — is high-distinctiveness habitat lost being compensated with like-for-like, or with cheaper low-distinctiveness creation on degraded land (the "certainty of net loss, uncertainty of net gain" concern), and how often is the statutory credit backstop used?

**Approach and identification.** This is a measurement paper first, causal second — the correct altitude for the programme's Q1 survivors (PROGRAMME-REPORT §3i). Assemble the full register (point locations, local planning authority, baseline/planned/allocated habitats and condition) and join to (i) the open **planning-application/permission** record and (ii) IMD/nature-deprivation indices at LSOA. Descriptive market-structure statistics; a gravity/mismatch model of allocation distance vs development location; a habitat-distinctiveness transition matrix (lost vs created). Identification is about **characterising the estimand honestly** (which developments appear, minimum-threshold selection, the on-site vs off-site vs credit split) rather than a treatment effect — the register is a census of the off-site segment, not a sample.

**Lead dataset — verified.** *Biodiversity Gain Site Register*, Natural England, published on data.gov.uk (`data.gov.uk/dataset/0af94174-...`) and the Defra environment data platform (`environment.data.gov.uk/dataset/6c0d712b-...`); **updated daily**, no public access constraints (Natural England copyright/database right). The companion Biodiversity Net Gain Map exposes reference numbers, LPA, and baseline/planned/allocated/condition habitat detail. Planning applications are open. **Access status: fully open, live since Feb 2024.**

**Novelty scan (topic + data source).**
1. zu Ermgassen et al. (*One Earth*/*ScienceDirect*, "Net Gain: Seeking Better Outcomes for Local People") — ex-ante, pre-mandate, argues offsets tied to development or cost-minimised poorly serve disadvantaged communities. **Delta: they modelled the risk before the market existed; SUS-1 measures whether it materialised in the live register.**
2. Exeter LEEP (2026, "targeting offsets doubles conservation gains") — a spatial-optimisation counterfactual. **Delta: normative optimisation vs an ex-post audit of realised allocations.**
3. Oxford Leverhulme "promises and pitfalls of BNG" (grey literature) — qualitative/desk review. **Delta: SUS-1 is the quantitative census of the register's first two years.**

**Q1 ladder:** Nature Sustainability → Global Environmental Change → Ecological Economics → Land Use Policy. (A market-microstructure/pricing framing could reach a finance-adjacent outlet if unit prices become observable.)

**Why it wins:** a brand-new statutory market with a fully open register that almost nobody has audited empirically yet; the pre-mandate modelling literature has laid down testable predictions that the register can now confirm or refute. First-mover, low identification risk, high policy salience.

**Programme fit:** new nature-finance pillar; reuses the streaming-aggregate discipline built for the EPC register (§6) for the planning join.

---

## SUS-2. Stranded Liabilities: Decommissioning Provisions Against Operator Solvency

**Sub-sector: just transition / financial stability · Tier 1–2 · Identification risk: moderate**

**Working title:** *"Who Pays to Clean Up the North Sea? Decommissioning Provisions, Operator Solvency, and the Contingent Public Liability"*

**The gap.** The UK faces a **£44.5bn** (NSTA 2025, 2024 prices) UKCS decommissioning bill, of which HMRC estimates taxpayers bear roughly **£24bn** through decommissioning tax relief, plus the residual cost of any operator that cannot pay: 19 default-triggered Treasury payments (~£347m) had already been made by 2023–24. There is **no legal requirement to pre-fund**; operators merely recognise a provision under IAS 37 / FRS 102 in their statutory accounts. As majors sell mature assets to thinly-capitalised late-life independents, a solvency-timing mismatch opens: the liability crystallises exactly when the cash flow that funds it is exhausted. The financial-stability and just-transition dimensions of this are covered only in **grey literature** (Carbon Tracker "Overlooked"; IEEFA; the Public Accounts Committee) — there is no peer-reviewed paper that links **operator-level decommissioning provisions and balance-sheet capacity** to their **share of physical UKCS liability** to quantify the contingent public exposure and predict which operators are the credit weak points.

**Research questions.**
- RQ1: Across UKCS operators, how well does each operator's recognised decommissioning provision and balance-sheet liquidity cover its share of asset-level decommissioning obligation, and where are the largest coverage gaps concentrated (by operator type, asset age, ownership vintage)?
- RQ2: Did the transfer of late-life assets from majors to independents systematically move liabilities onto weaker balance sheets (an event study around large asset-package transactions)?
- RQ3: What operator-level distress indicators (provision growth vs cash generation, going-concern language, gearing) predict the default events that trigger the public backstop, and what is the implied distribution of contingent taxpayer exposure?

**Approach and identification.** Link the **NSTA open field/infrastructure/operator register** (fields, installations, operators, licences — CSV/GeoJSON/API) to **operator statutory accounts on Companies House** (decommissioning provisions, going-concern notes, gearing) and to the published NSTA/HMRC exchequer-cost estimates. Construct an operator-level coverage ratio (provision + liquidity vs allocated liability). Event studies around major asset-transfer transactions for the liability-shifting question; survival/distress modelling for RQ3. **Identification honesty:** provisions are self-reported estimates and asset-level cost is confidential in the security deeds, so the paper's contribution is a *bounded* public reconstruction with explicit uncertainty, not a precise per-operator number — stated as such up front (the §3a discipline).

**Companies House constraint (flagged, §6):** operator distress/default events for RQ3 need forward-accruing status; the monthly snapshot already running (`ch_snapshot.py`) covers this. The dataset population here (a few hundred UKCS operators) is small enough that a hand-curated event history from the Gazette and public administration filings is also feasible without waiting.

**Lead dataset — verified.** *NSTA Open Data* (`nstauthority.co.uk/data-and-insights`; also harvested to data.gov.uk): fields, wells, infrastructure, operators, licences, downloadable as CSV/KML/shapefile/GeoJSON via webmap and API — **open**. *UKCS Decommissioning Cost and Performance Update 2025* and *Estimates of the Remaining Exchequer Cost of Decommissioning* (Dec 2024) — **open PDFs**. *Companies House* accounts — **open** (iXBRL). **Access status: all open.**

**Novelty scan (topic + data source).**
1. Carbon Tracker, "Overlooked: Why oil and gas decommissioning liabilities pose overlooked financial stability risk" — **grey literature, no operator-level solvency linkage; SUS-2 supplies the peer-reviewed, data-linked version.**
2. UK Public Accounts Committee, "Public cost of decommissioning oil and gas infrastructure" — a policy audit of aggregate exchequer cost. **Delta: SUS-2 disaggregates to operator-level coverage and predicts the default weak points.**
3. IEEFA offshore-decommissioning financial-assurance work (Australia-focused, 2026) — different jurisdiction, no UK operator-accounts join. **Delta: UK-native, Companies House × NSTA linkage.**

**Q1 ladder:** Energy Policy → Journal of Financial Stability → Energy Economics. (A pure just-transition/regional framing could reach Global Environmental Change.)

**Why it wins:** a live, quantified public contingent liability with no peer-reviewed treatment, answerable entirely from two open registers the programme already knows how to parse; strong policy engagement (HMT, NSTA, PAC) and a clean just-transition narrative (who bears the cleanup cost of the wind-down).

---

## SUS-3. Who Lives Downstream of the Spills

**Sub-sector: distributional / environmental justice · Tier 2 · Identification risk: low-moderate**

**Working title:** *"The Social Geography of Sewage: Storm-Overflow Discharges, Deprivation, and Coastal Communities in England"*

**The gap.** As of the 2024 and 2025 annual returns, **every storm overflow in England has an event-duration monitor** — the first complete national census of discharge frequency and duration. Reporting to date (Environment Agency, water companies) is almost entirely **aggregate national and per-company trend** ("spills fell 35% in 2025"). The **distributional question is unexamined**: are the worst-spilling overflows disproportionately upstream of, or on the coast beside, more deprived communities and lower-grade bathing waters? The environmental-justice literature in England is dense on air quality and flood risk but has **not** been run on the now-complete sewage-monitoring census. This is a measurement-and-distribution paper on a dataset that only became a full census in the last two years.

**Research questions.**
- RQ1: Conditional on catchment and rainfall, is storm-overflow spill frequency/duration socially patterned — do overflows discharging routinely (20+ spills/year) sit disproportionately near more deprived populations (IMD) and designated bathing waters?
- RQ2: Did the sharp 2024→2025 reduction in spills accrue evenly, or did investment-driven improvement favour higher-amenity/less-deprived catchments (a distributional reading of the reduction)?
- RQ3: Is spill performance correlated with the operating water company's financial-resilience indicators (a bridge to the sector's distress story), and does poor environmental performance cluster with weak balance sheets?

**Approach and identification.** Join the **EDM annual returns** (per-overflow spill count and duration, geolocated, per WaSC) to (i) IMD at LSOA around each overflow, (ii) the DEFRA bathing-water classification and location register, and (iii) HadUK-Grid or EA rainfall to condition on hydrological load (a routine spill in a wet upland catchment is not the same signal as one in a dry lowland one — the confound the EA's own aggregate reporting ignores). Spatial-econometric association models with rainfall/catchment controls; a distributional decomposition of the 2024→2025 improvement by deprivation quantile. Identification is associational and stated as such; the rainfall/catchment conditioning is the methodological care that separates a social gradient from a hydrology gradient.

**Lead dataset — verified.** *Event Duration Monitoring – Storm Overflows – Annual Returns*, Environment Agency, on data.gov.uk (`data.gov.uk/dataset/19f6064d-...`) and `environment.data.gov.uk` — annual files 2020–2025, per-overflow spill count and duration for all 10 English WaSCs, **open**. Complete-census coverage (every overflow monitored) from 2024. DEFRA bathing-water data, IMD, HadUK-Grid — **all open**. **Access status: fully open.**

**Novelty scan (topic + data source).**
1. Environment Agency EDM annual publications / "Bathing Season 2025 EDM data analysed" — official aggregate trend reporting, **no deprivation or distributional dimension.** Delta: SUS-3 adds the social geography.
2. House of Commons Library "Sewage discharges" briefing — descriptive national summary. **Delta: SUS-3 is a spatial-distributional econometric study, not a summary.**
3. English environmental-justice literature on flood risk (Sayers et al.) and air quality — establishes the method for other hazards. **Delta: first application to the complete storm-overflow monitoring census.**

**Q1 ladder:** Global Environmental Change → Ecological Economics → Environmental Research Letters → Water Research (for a water-sector framing). Fast first result → a letters outlet.

**Why it wins:** a politically white-hot dataset (sewage is front-page in the UK) that has never been analysed distributionally at monitor-complete resolution; the rainfall-conditioning move is a defensible methodological contribution that pre-empts the obvious referee objection.

---

## SUS-4. Does Adaptation Money Reach the Exposed and the Poor?

**Sub-sector: adaptation / distributional · Tier 2 · Identification risk: moderate (crowding risk — see delta) · Execute with a tight delta**

**Working title:** *"Grant-in-Aid and the Geography of Protection: A Scheme-Level Audit of England's £7.9bn Flood-Defence Programme"*

**The gap.** England is committing a record **£7.9bn** flood/coastal capital programme (840,000 properties, to 2035) allocated through a benefit-cost "partnership funding" formula. The Environment Agency's own research establishes that deprived and coastal communities are disproportionately *exposed* to flood risk; what is **not** independently audited is whether the **realised capital allocation** across the ~2,000 individual schemes actually flows to the exposed and the deprived, or whether the cost-benefit funding rule is structurally regressive (big capital schemes are easiest to justify where property values, and therefore avoided damages, are highest). The scheme-level programme data (project, location, households protected, project type, funding) is open with an API, but it has not been joined to deprivation and hazard for a procedural-justice audit of the *new* programme.

**Research questions.**
- RQ1: Across the scheme portfolio, is capital investment (and households-protected per pound) progressive, flat, or regressive with respect to IMD, conditional on modelled flood-risk exposure?
- RQ2: Does the partnership-funding benefit-cost rule mechanically divert investment toward high-property-value catchments, leaving low-value but high-exposure (often coastal, often deprived) communities structurally underfunded?
- RQ3: Did the 2024 funding-formula reforms (stated emphasis on fairness) change the deprivation gradient of allocations relative to the prior programme?

**Approach and identification.** Join the **FCERM capital-programme scheme table** (location, project type, households protected, benefit, funding source) to IMD at LSOA and to the EA flood-risk maps (RoFRS / National Flood Risk Assessment) for the exposure control. Concentration-curve / distributional-incidence analysis of investment per exposed household by deprivation decile; a before/after comparison of the pre- and post-reform programme vintages for RQ3. Identification is a distributional-incidence audit conditional on exposure, stated associationally.

**Crowding risk — stated honestly (the §3b discipline).** The EA is *itself* actively working flood-risk inequality (a June 2026 EA blog "Tackling flood risk inequality"; the 2022 update to the 2006 social-distribution analysis). This is the highest crowding risk in the six. **The defensible delta is narrow and specific:** the EA's published work audits *exposure* (who is at risk) and its own *policy intent*; it does not publish an independent econometric incidence audit of *realised scheme-level capital allocation* under the *new* £7.9bn programme and the 2024 formula reform. If, on a nearest-neighbour recheck at G3, the EA or a third party has published that specific audit, this candidate is withdrawn or repositioned — exactly the pre-build check that would have saved UK-4/UK-5.

**Lead dataset — verified.** *Programme of FCERM schemes / Capital Programme*, Environment Agency (`environment.data.gov.uk/asset-management/...`; GOV.UK "Programme of flood and coastal erosion risk management schemes") — scheme-level, updated annually in March, JSON/HTML via API, includes project type and properties benefiting — **open**. EA flood-risk maps and IMD — **open**. **Access status: fully open.**

**Novelty scan (topic + data source).**
1. Environment Agency social-distribution analyses (2006; 2022 update) and the 2026 "Tackling flood risk inequality" work — **exposure and policy-intent focused; SUS-4's delta is the realised-allocation incidence audit under the new programme.**
2. Sayers et al., flood-disadvantage indices — a vulnerability-mapping contribution, not an allocation audit. **Delta: SUS-4 audits where the money went, not where the risk is.**
3. ONS "Investment in flood defences, UK" — national accounting aggregate. **Delta: scheme-level distributional incidence.**

**Q1 ladder:** Climate Policy → Global Environmental Change → Ecological Economics → (Regional Studies for a spatial-policy framing).

**Why it wins:** a large, topical, open scheme-level dataset with a clean distributional question and immediate policy relevance; **but** it carries the portfolio's highest crowding risk and must clear a tight G3 nearest-neighbour recheck before build.

---

## SUS-5. Same Budget, Greener Label? Sovereign Green-Gilt Additionality

**Sub-sector: green finance · Tier 2–3 · Identification risk: moderate · Explicitly NOT a greenium estimate**

**Working title:** *"Use of Proceeds or Change of Label? Tracing the Additionality of the UK's £50bn Green Financing Programme"*

**The gap.** The UK has raised **£43.4bn+** since Sept 2021 through green gilts and Green Savings Bonds, with HMT publishing annual **Allocation Reports** that tag proceeds to named expenditure lines (39 expenditures in the FY2023–24 report). The finance literature on sovereign green bonds is dominated by the **greenium** (a pricing question the programme's excluded list explicitly rules out — and which is contested and near-saturated). The **under-examined question is additionality**: are green-gilt proceeds financing *new* environmental expenditure, or **relabelling budget lines that would have existed anyway** given the fungibility of public money? Lam & Wurgler's NBER work ("Green Bonds: New Label, Same Projects") ran exactly this on US corporate/municipal issuers and found ~2% genuinely novel green features — **it has not been run on a sovereign programme with disclosure as granular as the DMO's.** This is a governance/additionality audit, not a spread study.

**Research questions.**
- RQ1: Do the specific expenditure lines named in the UK Allocation Reports show a discontinuous *increase* in real spend after green-gilt financing began, relative to comparable non-green budget lines and to their own pre-programme trajectory (a difference-in-differences on departmental spending)?
- RQ2: What share of allocated proceeds refinances pre-existing/ongoing programmes vs initiates new expenditure, applying the Lam–Wurgler "new label, same project" taxonomy to the sovereign case?
- RQ3: Does the reporting itself meet its own additionality and impact-reporting claims — a reproducibility audit of the impact metrics in the allocation/impact reports (the §3d discipline applied to a public issuer)?

**Approach and identification.** Take the named expenditure lines from the successive **Green Financing Allocation Reports**, match each to its line in **public departmental spending / Spending Review** data, and run a DiD on real expenditure around the financing date against matched non-green lines. Additionality taxonomy per RQ2. Identification limits stated plainly: public-money fungibility means a clean causal additionality estimate is impossible in principle (the paper's own central finding), so the contribution is a *bounded* additionality assessment plus a governance/reporting-quality audit, not a point causal effect.

**Lead dataset — verified.** *UK Government Green Financing Allocation Reports* (HMT/DMO, Oct 2024 and prior; `dmo.gov.uk`, GOV.UK "UK Government Green Financing Programme") — named expenditures, amounts allocated, impact metrics — **open PDFs/data**. Departmental spending / Spending Review 2025 data — **open**. **Access status: fully open.**

**Novelty scan (topic + data source).**
1. Lam & Wurgler, "Green Bonds: New Label, Same Projects" (NBER w32960) — the method, on **US corporate/municipal** issuers. **Delta: SUS-5 is the first sovereign-programme application, exploiting the DMO's unusually granular line-item allocation disclosure.**
2. BIS "Sovereigns and sustainable bonds" and IMF WP 2024/120 — descriptive/market-development pieces flagging the fungibility problem conceptually. **Delta: SUS-5 tests it empirically against real spending data.**
3. "The unbearable lightness of the sovereign greenium" (CEPR) — a **pricing** study. **Delta: SUS-5 is explicitly an additionality/use-of-proceeds audit, not a greenium estimate (respecting the excluded list).**

**Q1 ladder:** Climate Policy → Journal of Cleaner Production → Ecological Economics → (Journal of Banking & Finance only if a credible market-outcome channel is added, but the framing is deliberately non-pricing).

**Why it wins:** a well-known method not yet applied to a sovereign programme with disclosure this granular; sidesteps the saturated greenium debate entirely; strong policy salience as the programme scales toward £50bn+.

**Caveat:** additionality is intrinsically hard to identify from fungible public money — the paper must land as a *bounded assessment plus reporting-quality audit*, and its abstract-carrying statistic (RQ1's DiD coefficient) must be stress-tested against the obvious confound (green lines are chosen precisely because they were already growing) before any construction defence (§3c).

---

## SUS-6. The Post-Brexit Carbon-Cost Wedge

**Sub-sector: carbon markets / disclosure · Tier 3 · Identification risk: moderate-high (crowding + design) · Opportunistic**

**Working title:** *"Two Prices for One Tonne: The UK–EU ETS Divergence, Free Allocation, and the Effective Carbon Cost on UK Installations"*

**The gap.** Since Jan 2021 the UK ran its own ETS, and UK and EU allowance prices have **diverged materially** at times — meaning otherwise-identical installations on either side of the Channel have faced different effective carbon costs, an unusual natural wedge. The UK ETS Registry now publishes installation-level compliance and (post-consultation) verified-emissions data. The carbon-leakage/free-allocation question has recent UK treatment (e.g. a 2025 *JEEM*-adjacent study on UK carbon pricing, compensation, and manufacturing competitiveness), so the *competitiveness* angle is partly taken. The **less-worked measurement question** is the installation-level *effective carbon-cost wedge* created by the UK–EU price divergence net of free allocation, its distribution across sectors and firms, and the anticipation of the **UK CBAM (2027)** — with a bridge to firm-level real outcomes via Companies House.

**Research questions.**
- RQ1: Installation by installation, how large is the effective carbon-cost wedge (UK vs EU allowance price × net-of-free-allocation short position), and how is it distributed across sectors and firm sizes?
- RQ2: Did the divergence and free-allocation generosity correlate with investment, output, or distress signals in the operators' Companies House accounts (a firm-outcome bridge, stated associationally)?
- RQ3: Are CBAM-2027 anticipation effects detectable in the compliance behaviour of exposed installations as the policy date approaches?

**Approach and identification.** Build the installation-level panel from **UK ETS Registry public reports** (verified emissions, allocations, surrenders) and price series (UK ETS auctions/ICE; EU ETS/EUTL for the comparison), compute the net wedge, and describe its distribution; link operators to Companies House for RQ2. Identification is the weakest of the six and stated as such: the UK–EU price gap is not randomly assigned, free-allocation baselines are endogenous, and the firm-outcome link is associational — so the honest contribution is a **measurement paper** on the wedge and its distribution, with the firm-outcome and CBAM-anticipation pieces as exploratory extensions, not causal claims.

**Lead dataset — verified.** *UK Emissions Trading Registry public reports* (`reports.view-emissions-trading-registry.service.gov.uk`) and DESNZ UK ETS reports collection — installation compliance/verified-emissions data (publication scope expanded after the 2024 registry-data-publication consultation) — **open**. *EU ETS / EUTL* — **open**. UK ETS auction results — **open**. Companies House — **open**. **Access status: open (confirm the exact installation-level emissions fields at G1, since publication scope was recently widened by consultation).**

**Novelty scan (topic + data source).**
1. 2025 UK carbon-pricing/compensation/competitiveness study (ScienceDirect, JEEM-adjacent) — **firm-level competitiveness and compensation, already done.** Delta: SUS-6 is the price-divergence *wedge measurement*, not a competitiveness-of-compensation study.
2. EUTL free-allocation and carbon-leakage literature (Phase III onward) — **EU-focused, pre-divergence.** Delta: SUS-6 exploits the post-Brexit two-price structure specifically.
3. UK Trade Policy Observatory / DESNZ carbon-leakage consultation analyses — policy/grey material. **Delta: an installation-level empirical wedge panel.**

**Q1 ladder:** Energy Economics → Energy Policy → Climate Policy. (Avoid a carbon-intensity-spread cross-section framing — excluded-list territory; keep it a wedge-measurement paper.)

**Why it wins / why Tier 3:** a genuinely unusual natural wedge (two prices for one tonne) with newly-widened open installation data and a live CBAM window — but the competitiveness angle is partly occupied, the identification is the weakest of the six, and the installation-emissions publication scope must be confirmed at G1. Execute only if the wedge-measurement framing survives a G3 recheck against the fast-moving UK-ETS literature.

---

## Cross-cutting notes for the orchestrator

- **Data verification summary:** all six lead datasets confirmed **open and public** this session — BNG register (daily, data.gov.uk / environment.data.gov.uk), NSTA open field/operator data (CSV/GeoJSON/API), EA EDM annual returns (2020–2025, monitor-complete from 2024), EA FCERM scheme programme (annual, API), DMO/HMT Green Financing Allocation Reports (open PDFs/data), UK ETS Registry public reports + EUTL (open; confirm installation-emissions field scope at G1).
- **Sub-sector coverage:** nature/biodiversity finance (SUS-1), just transition & stranded-liability financial stability (SUS-2), distributional/environmental justice (SUS-3, SUS-4), green finance/sovereign debt (SUS-5), carbon markets/disclosure (SUS-6) — the full breadth requested.
- **Infrastructure reuse:** SUS-2 and SUS-6 reuse the Companies House iXBRL parser and the forward-accruing snapshot (§6); SUS-1 and SUS-4 reuse the EPC-register streaming-aggregate pattern for large spatial joins.
- **Ranking for execution:** SUS-1 (cleanest gap-to-data, brand-new open register) and SUS-2 (quantified public liability, no peer-reviewed treatment) are the two Tier-1 starts; SUS-3 is a fast, topical distributional paper; SUS-4 and SUS-5 are strong but each carries a specific pre-build check (crowding for SUS-4, additionality-identification for SUS-5); SUS-6 is opportunistic.
- **Learnings applied:** every candidate states its identification limit up front, is pitched at measurement altitude where the causal design is thin (§3a, §3i), and carries a topic-and-data-source novelty delta rather than a title-only claim (§3b). SUS-4 and SUS-6 explicitly flag their crowding/identification risk and route through a G3 nearest-neighbour recheck.
