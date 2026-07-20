# UK20 — Compensation on the Ground: An Ex-Post Audit of England's Biodiversity Net Gain Market, February 2024 to 2026

Candidate code SUS-1 · Pillar: sustainability / nature and biodiversity finance · Sector: statutory biodiversity market (Biodiversity Net Gain)
Tier 1 · Identification risk: low (measurement and market-structure led) · Flagship of the sustainability wave
Status: SCAFFOLD to G1 complete (Stage-0 gate PASS) · Added 2026-07-20

Target ladder: Nature Sustainability then Global Environmental Change then Ecological Economics then Land Use Policy. A market-microstructure or pricing framing could reach a finance-adjacent outlet if unit prices become observable.

## The gap
Mandatory Biodiversity Net Gain became law for major developments in England in February 2024: every qualifying development must deliver a 10 percent net gain, and off-site delivery is recorded in a public Biodiversity Gain Sites Register operated by Natural England. The entire published literature on BNG spatial outcomes and distributional consequences is ex-ante simulation and impact-assessment modelling written before the statutory market existed and before any register was populated. Nobody has yet audited the realised market: where gain sites actually are, what habitats are actually being banked against what is being lost, how concentrated supply is, and whether the spatial pattern matches or contradicts the pre-regime warnings. The register is new, open, and daily-updated, which is a first-mover window that closes as soon as the first empirical audit appears.

## Research questions
- RQ1: What is the realised spatial relationship between where development destroys habitat (the development's local planning authority) and where compensating units are registered (the gain-site location) — is there systematic displacement of nature away from the developing, often more nature-deprived and more urban, areas, as the ex-ante modelling warned?
- RQ2: How concentrated is the supply side (Herfindahl on responsible bodies and habitat banks; share of sites and units held by a handful of large brokers), and does concentration predict unit pricing where price is observable?
- RQ3: What is the habitat-type trade — is high-distinctiveness habitat lost being compensated with like-for-like, or with cheaper low-distinctiveness creation on degraded land (the certainty of net loss, uncertainty of net gain concern), and how often is the statutory credit backstop used?

## Approach
This is a measurement paper first, causal second, which is the correct altitude for the programme's Q1 survivors. Assemble the full register (point grid references, responsible bodies, baseline and improvement habitats with type and condition, allocations to developments with LPA and planning reference) and join to (i) the open planning-application record via planning reference and LPA, (ii) the open Statutory Biodiversity Metric habitat lookup for distinctiveness bands, and (iii) IMD and nature-deprivation indices at LSOA around the gain-site grid reference. Descriptive market-structure statistics; a gravity or mismatch model of allocation distance versus development location; a habitat-distinctiveness transition matrix (lost versus created). Identification is about characterising the estimand honestly (which developments appear, the minimum-threshold selection, the on-site versus off-site versus statutory-credit split) rather than a treatment effect: the register is a census of the off-site segment, not a sample.

## Lead datasets
1. Biodiversity Gain Sites Register, Natural England (the lead dataset, downloaded and verified). Open JSON service at `https://environment.data.gov.uk/bng` behind the public search UI at `environment.data.gov.uk/biodiversity-net-gain`; catalogued on data.gov.uk (`0af94174-e795-4fa2-82c2-809bfe7007ab`) and the Defra environment data platform (`6c0d712b-4716-4da9-923c-8d7cb127bff5`). Updated daily, Open Government Licence v3.0, no public access constraints. Provides per-site grid reference, site size, responsible bodies, baseline and improvement habitats (type, size, condition, intervention type), and allocations to developments (developer reference, LPA, planning reference, allocated units). See DATA-MANIFEST.md.
2. Planning-application record (join target, G2 pull). Open planning data via planning.data.gov.uk and LPA registers, joined on planning reference and LPA. Key present and 100 percent populated in the register; the bulk pull is a later gate.
3. Statutory Biodiversity Metric habitat lookup, Natural England (auxiliary, G2 pull). Open habitat list mapping habitat type to distinctiveness band, needed for the RQ3 distinctiveness transition matrix.
4. English Indices of Deprivation 2019 at LSOA (auxiliary, G2 pull). Open, for the nature-deprivation join around the gain-site grid reference.

## Nearest neighbours and the delta
1. zu Ermgassen et al. (One Earth, "Net Gain: Seeking Better Outcomes for Local People") — ex-ante, pre-mandate, argues offsets tied to development or cost-minimised poorly serve disadvantaged communities. Delta: they modelled the risk before the market existed; UK20 measures whether it materialised in the live register.
2. Exeter LEEP (2026, "targeting offsets doubles conservation gains") — a spatial-optimisation counterfactual. Delta: normative optimisation versus an ex-post audit of realised allocations.
3. Oxford Leverhulme "promises and pitfalls of BNG" (grey literature) — qualitative desk review. Delta: UK20 is the quantitative census of the register's first two years.

The delta is the conjunction: the first empirical, census-scale, ex-post audit of the realised off-site BNG market (spatial displacement, supply concentration, and the habitat-distinctiveness trade), on open register data, testing predictions the pre-mandate modelling laid down.

## Guardrails
- Measurement-first: the contribution is an honest census and characterisation of the off-site segment, not a causal treatment effect. The estimand is stated up front (off-site register only; on-site delivery and statutory credits are out of frame; minimum-threshold selection into the register).
- MDE for nulls: where an association is tested (for example concentration versus price, or spill of units away from deprived areas) and comes back null, report the minimum detectable effect at the achieved sample, not a bare non-significance.
- Class-conditional and rare-event care: report on rare but high-salience cells (removed sites, statutory-credit use, very-high-distinctiveness baseline loss) separately rather than folding them into an average; a census of 312 sites is small enough that tail cells must be shown, not averaged away.
- Public data only, Open Government Licence; no account, no login, no wall bypass. Everything computed in the shared Python venv, deterministic, real printed numbers only.
- House style: no em dashes, British spelling, no bold or italic emphasis in prose.

## Stage gates
- G0 scaffold: this SPEC (done).
- G1 data-real: register downloaded (312 sites, 2419 allocations), loads in pandas, DATA-MANIFEST.md written; Stage-0 gate implemented and run against real data with an honest verdict (done, verdict PASS, see STAGE0.md).
- G2 results-real: pull the planning record, the Statutory Metric distinctiveness lookup, IMD at LSOA; build the three analyses (spatial displacement, concentration, distinctiveness transition) in a deterministic pipeline; QA audit; the abstract-carrying statistic named and attacked first. Install or work around geopandas/pyproj for the LSOA join (absent from the shared venv).
- G3 draft: references verified, nearest-neighbour delta stated, estimand and caveats written.
- G4 .docx via the shared converter.
- G5 red-teamed by three referees and revised. Then the critical commentary and programme report are updated to include the paper.

## Known caveats carried from Stage-0 (do not block the design)
- Registration or start date is present for only 132 of 312 sites in the single 2026-07-17 snapshot; a within-register time series of registration dynamics needs the register's daily snapshots accrued forward (a cron-accrual item, consistent with the programme's snapshot discipline). The three stated RQs are cross-sectional and are not blocked by this.
- The development side is observed at LPA granularity, not as a point; RQ1 displacement is therefore gain-site-point versus development-LPA, an honest estimand the proposal already anticipated (development location via the planning record).
- The LSOA and IMD polygon join and the OSGB36 to WGS84 transform need geopandas and pyproj, which are absent from the shared venv; this is G2 tooling, not a data blocker. Grid references parse to easting and northing in pure Python for distance work.
- The distinctiveness-band transition needs the open Statutory Biodiversity Metric habitat lookup joined on habitat type; the type and broad-group transition matrix builds from the register alone now.
- Responsible-body names need light entity resolution (RSK Biocensus appears in three variants); the concentration result is robust to it.
