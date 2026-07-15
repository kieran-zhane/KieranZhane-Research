# Public Datasets Inventory: Energy/Sustainability × Credit Risk × Data Science

**Prepared:** 15 July 2026
**Purpose:** Verified inventory of publicly available datasets to support a PhD by publication (Q1 journal targets) using only public data, at the intersection of credit risk, energy/climate/sustainability, and ML methods.

**Verification legend:**
- ✅ **Verified July 2026** — existence and access terms confirmed via provider website/search this month.
- 🟡 **Partially verified** — provider confirmed to exist; some access details (fees, exact coverage) could not be confirmed and should be checked before committing a paper to the dataset.
- ⚠️ **Status changed / at risk** — dataset exists but was recently retired, frozen, or is under regulatory threat; noted explicitly.

Access-term shorthand: *Open* = direct download, no account. *Free-reg* = free but requires account/registration. *Academic* = free/discounted only with academic affiliation or agreement. *Paid* = fee required. *Secure* = safe-room/accredited-researcher access only.

---

## A. Credit / Loan-Level Data

| Dataset | Provider / URL | Access | Unit; span; geography | Status |
|---|---|---|---|---|
| Single-Family Loan Performance Data | Fannie Mae — capitalmarkets.fanniemae.com → Data Dynamics | Free-reg (Data Dynamics account) | Loan-month; acquisitions ~2000–present, quarterly updates; US, state/MSA/3-digit ZIP | ✅ |
| Single-Family Loan-Level Dataset (SFLLD) | Freddie Mac — freddiemac.com/research/datasets/sf-loanlevel-dataset (via Clarity Data Intelligence) | Free-reg, non-commercial licence | Loan-month; ~55M loans originated 1999–2025Q3; US, state/MSA/3-digit ZIP | ✅ |
| HMDA Loan Application Register | CFPB/FFIEC — ffiec.cfpb.gov/data-browser | Open | Application-level; 2007–2024 (expanded fields 2018+); US, **census tract** | ✅ (stable; not re-fetched this month) |
| Bank Call Reports (FFIEC 031/041/051) | FFIEC CDR — cdr.ffiec.gov/public + FFIEC bulk download | Open | Bank-quarter; 1976–present (bulk from 2001); US | ✅ (stable) |
| Credit Union Call Reports | NCUA — ncua.gov/analysis/credit-union-corporate-call-report-data | Open (quarterly ZIPs) | CU-quarter; 1994–present; US | ✅ (stable) |
| LendingClub loan book | Kaggle mirrors (e.g., `wordsforthewise/lending-club`); Zenodo record 11295916 | Free-reg (Kaggle) — **no longer distributed by LendingClub** | Loan-level; 2007–2018 accepted + rejected apps; US, state/3-digit ZIP | ⚠️ frozen, mirror-only |
| Prosper loans | Kaggle snapshot (113,937 loans, 81 vars); prosper.com listing/sales reports + SEC 424B3 filings | Mixed: Kaggle open; current data needs Prosper account/API | Loan/listing-level; ~2006–2014 (snapshot), 2019+ via prospectus reports | 🟡 |
| SBA 7(a) & 504 FOIA loan data | SBA — data.sba.gov/dataset/7-a-504-foia | Open (CSV, quarterly refresh) | Loan-level; **all loans approved since 1990**, incl. charge-off/default status and gross charge-off amounts; US, borrower city/state/ZIP, NAICS, lender | ✅ |
| CFPB Consumer Complaint Database | consumerfinance.gov/data-research/consumer-complaints | Open (API + bulk CSV) | Complaint-level (~millions), with opt-in narratives; 2011–present, near-daily updates; US, state + 3-digit ZIP | ✅ (stable) |
| European DataWarehouse (EDW) | eurodw.eu (EDITOR / EDVANCE) | **Not open.** Commercial repository; academic access historically granted via research agreements — contact enquiries@eurodw.eu | Loan-level ABS/RMBS/SME/auto/consumer; 2013–present; EU + UK | 🟡 — terms individually negotiated |
| Credit aggregates | World Bank Global Financial Development DB; IMF IFS/FSIs/Global Debt Database; **BIS total credit & credit-to-GDP gaps** (data.bis.org) | Open | Country-quarter/year; decades; global | ✅ (stable) |
| TRACE corporate bond transactions | FINRA — finra.org/filing-reporting/trace/historic-academic-data; also via WRDS | **Academic, paid but cheap:** $500 setup + $500/yr for the Academic Corporate Bond TRACE product (36-month delayed, uncapped volumes, includes 144A). Not free. | Transaction-level; 2002–present minus 36 months; US | ✅ |
| CDS | DTCC Public Price Dissemination (pddata.dtcc.com, CFTC real-time slices); DTCC Trade Information Warehouse aggregate reports | Open but awkward: real-time tick slices and weekly aggregates, **no free long-history single-name spread panel** | Trade/aggregate; 2013–present | ✅ (limitation confirmed) |
| Credit rating actions — EU | **ESMA CEREP** (cerep.esma.europa.eu): semi-annual rating activity, default rates, transition matrices by CRA/asset class/region; **ESMA European Rating Platform** for individual ratings | Open | CRA-statistics (CEREP) and instrument/issuer ratings (ERP); 2010–present; EU-registered CRAs | ✅ |
| Credit rating histories — US | **SEC Rule 17g-7(b) rating history files**, published on each NRSRO's website in XBRL (e.g., S&P: disclosure.spglobal.com/ratings/en/regulatory/ratingshistory) | Open (free-reg on some agency sites); 12–24-month disclosure delay | **Every rating action** on ratings outstanding since June 2012, all 10 NRSROs; global issuers | ✅ |
| Corporate bankruptcies | **Florida-UCLA-LoPucki BRD** — lopucki.law.ufl.edu | Open (web) | Case-level, large public-company Chapter 11s; **Oct 1979 – Dec 2022, then frozen** (no updates after Dec 2022 per UCLA notice; UF site hosts it — check its "Updating" page for any resumption) | ⚠️ frozen |
| Corporate defaults, other | SEC EDGAR 8-K/petitions (open); Moody's/S&P annual default studies (open PDFs, aggregate only); Altman datasets (in papers) | Open | Varies | ✅ (stable) |

### Notes and known uses — Category A

- **Fannie Mae SFLPD / Freddie Mac SFLLD.** The workhorse public credit-risk datasets: origination files (FICO, LTV, CLTV, DTI, purpose, property type, channel) plus monthly performance (delinquency status, modifications, foreclosure, loss severity components on credit events). Both require a free registration (Fannie via Data Dynamics; Freddie via Clarity) and permit academic/non-commercial use. Used in hundreds of papers, including deep-learning mortgage-risk work (e.g., Sirignano–Sadhwani–Giesecke-style models are routinely replicated on these public files) and climate papers. **Limitations:** standard datasets cover fixed-rate, fully amortizing, full-documentation conforming loans (selection); geography is coarse (state/MSA/3-digit ZIP), so tract-level climate linkage is impossible — use 3-digit-ZIP or county-of-MSA aggregation.
- **HMDA.** Application-level with action taken (originate/deny), loan amount, income, race/ethnicity/sex, and since 2018 rate spread, points/fees, DTI and CLTV bins, denial reasons, AUS. Census-tract geography is the key asset for climate linkage. Known uses in climate-credit: Ouazad & Kahn (RFS 2022, hurricanes and GSE securitization), Keys & Mulder (NBER, SLR and Florida housing). **Limitations:** no performance outcomes (approval only), no credit score in public file, tract suppressed in some modified-LAR fields.
- **SBA 7(a)/504 FOIA.** Genuinely underused: loan-level small-business lending **with observed defaults** (LoanStatus = CHGOFF, charge-off dates and amounts), borrower ZIP and NAICS since 1990, quarterly refresh, no registration. Supports small-business credit risk × disasters/energy-price shocks. Limitation: guaranteed-lending selection; no financials on borrowers (link by ZIP/NAICS).
- **LendingClub/Prosper.** LendingClub stopped publishing its download files after the retail platform closed (2020); the canonical 2007–2018 accepted/rejected files survive only as Kaggle/Zenodo mirrors. Fine for methods benchmarking; **provenance and staleness make them weak lead datasets for Q1 empirical papers** (referees have seen thousands of LC papers).
- **EDW.** ESMA/FCA-designated securitisation repository with ~2.5bn loan-level data points (RMBS, SME ABS, auto, consumer). Access is via commercial products (EDITOR/EDVANCE); academics have obtained data under bespoke agreements (papers in JAR/JBF used EDW SME and RMBS data, and EDW maintains a publication inventory). **Do not assume free access — email them before building a proposal on it.**
- **Ratings.** The combination of **ESMA CEREP** (EU: default rates and transition matrices by agency) and **SEC 17g-7 XBRL rating history files** (US: the entire post-2012 action-level history of S&P, Moody's, Fitch and 7 others, free) is a little-known, fully public substitute for expensive ratings feeds. The 17g-7 files are clunky XBRL and delayed 12–24 months, which is why they are underused — an opportunity.
- **TRACE.** Not free, but at $500/yr the academic product is within any department's budget; note it if "public data only" is a hard constraint (WRDS Bond Returns is not free at all).
- **CDS:** effectively **no free research-grade single-name panel exists**; plan around it (use bond spreads from TRACE or ratings instead).

---

## B. Climate Physical Risk

| Dataset | Provider / URL | Access | Unit; span; geography | Status |
|---|---|---|---|---|
| National Risk Index (NRI) | FEMA — hazards.fema.gov/nri; download via OpenFEMA | Open (CSV/shapefile) | County and **census tract**; current snapshot (v1.20) + data archive; US; 18 hazards, Expected Annual Loss, social vulnerability, community resilience | ✅ |
| NFIP Redacted Claims v2 | OpenFEMA — fema.gov/openfema-data-page/fima-nfip-redacted-claims-v2 | Open (API + bulk) | Claim transaction (2M+); ~1978–present, monthly refresh; US; census tract, ZIP, rounded lat/lon, cause of loss, payout | ✅ |
| NFIP Redacted Policies v2 | OpenFEMA — .../fima-nfip-redacted-policies-v2 | Open | Policy transaction (80M+); ~2009–present; US, tract/ZIP | ✅ |
| Other OpenFEMA sets | Disaster Declarations Summaries; Individual Assistance (IHP) registrations; Public Assistance projects | Open | Declaration/registration-level; 1953–present; county | ✅ (stable) |
| First Street climate risk | firststreet.org/data-access; aggregate v2 stats on Zenodo (record 6459076) and AWS Open Data | **Aggregate stats (tract/ZIP/county/district) free**; property-level = paid | Aggregated flood/fire/wind/heat risk scores, current + 2050; US | ✅ |
| NOAA Storm Events Database | NCEI — ncei.noaa.gov/stormevents | Open (bulk CSV) | Event-level; 1950–present (all event types from 1996); US, county/zone; property & crop damage estimates | ✅ (stable) |
| Billion-Dollar Weather & Climate Disasters | NCEI — ncei.noaa.gov/access/billions | Open archive | Event-level aggregates 1980–2024; **RETIRED May 2025, no updates beyond CY2024; archive remains available** | ⚠️ retired |
| USGS hazards & hydrology | earthquake.usgs.gov (ComCat), waterdata.usgs.gov (NWIS streamflow) | Open | Event/gauge; long spans; US/global | ✅ (stable) |
| ERA5 reanalysis | Copernicus Climate Data Store — cds.climate.copernicus.eu | Free-reg | Hourly gridded (0.25°) weather 1940–present; global | ✅ (stable) |
| EU flood maps | JRC river flood hazard maps (data.jrc.ec.europa.eu); member-state Floods Directive maps; Copernicus EMS | Open | Gridded return-period flood depth; EU/global | ✅ (stable) |
| Wildfire perimeters | **MTBS** (mtbs.gov; burn severity 1984–present, US), **CAL FIRE FRAP** perimeters (California, 1878–present), NASA FIRMS active fire | Open | Fire polygon / detection; US & global | ✅ (stable) |

**Notes:** NRI + NFIP v2 + Storm Events are the backbone of US physical-risk credit papers because all carry sub-county geography. The NFIP policies file additionally reveals **insurance take-up**, the key mediator between hazard and credit loss. The billion-dollar disaster retirement (announced 8 May 2025, in line with NOAA staffing cuts) means papers should cite the archived 1980–2024 product or construct damages from Storm Events/EM-DAT instead. Federal climate-data continuity is a live risk in 2025–26: mirror any FEMA/NOAA/EPA extracts you rely on (DataLumos/ICPSR already archives FEMA NRI).

---

## C. Climate Transition / Emissions

| Dataset | Provider / URL | Access | Unit; span | Status |
|---|---|---|---|---|
| EPA GHGRP facility emissions | EPA FLIGHT (ghgdata.epa.gov) / Envirofacts | Open | Facility-year, ~8,000 large US facilities, 2010–2023 (RY2024 due Oct 2026 under delayed deadline) | ⚠️ **EPA proposed (Sept 2025) to rescind reporting for most source categories; if finalized, 2024 is likely the final year.** Historical data remains public/archived. |
| EU ETS (EUTL) compliance & transactions | EEA ETS Data Viewer (eea.europa.eu) + DG CLIMA files; cleaned relational DB at **euets.info** (Abrell) + `pyeutl` | Open | Installation-year verified emissions, free allocation, surrendered units, 2005–present; account-level transactions with 3-year lag; EU/EEA | ✅ |
| CDP | cdp.net/en/data | **Corporate questionnaire data: paid licence even for academics (subsidized fee, agreement required).** Cities/states/regions responses free on CDP Open Data Portal | Firm-year (or city-year) disclosures | ✅ (terms confirmed) |
| Carbon prices | **ICAP Allowance Price Explorer** (icapcarbonaction.com); **World Bank Carbon Pricing Dashboard** (carbonpricingdashboard.worldbank.org) | Open | ETS allowance prices daily (ICAP), instruments/coverage/prices by jurisdiction (WB); global | ✅ (stable) |
| Climate/TCFD disclosure text | **SEC EDGAR full-text search** (efts.sec.gov/LATEST/search-index?q=... ; UI at efts.sec.gov/LATEST) over 10-K/10-Q/8-K, 2001–present | Open (rate-limited) | Filing-level text; US registrants | ✅ (stable). Note the SEC's 2024 climate-disclosure rule was abandoned (SEC dropped its defense, 2025) — no structured US mandate; TCFD-style text must be mined from filings. |
| NGFS climate scenarios | NGFS/IIASA Scenario Explorer — data.ece.iiasa.ac.at/ngfs (Phase 5, Nov 2024); short-term scenarios on Zenodo | Open (guest login; licence allows research, forbids bulk redistribution) | Scenario-variable-region-year pathways incl. macro variables; global/regional | ✅ |
| Climate TRACE | climatetrace.org/data + API | Open | Asset/source-level emissions (352M+ assets, incl. ownership where available), monthly 2021–2024 + YTD estimates; global | ✅ |
| EDGAR emissions DB (JRC) | edgar.jrc.ec.europa.eu | Open | Country/sector/0.1° grid emissions, 1970–present; global | ✅ (stable) |
| SBTi target list; TPI scores | sciencebasedtargets.org (companies CSV); transitionpathwayinitiative.org (LSE TPI Centre) | Open | Firm-level targets / management-quality & carbon-performance scores | 🟡 (stable in past; not re-fetched this month) |

**Notes:** EUTL is the standout: a full census of regulated European emitters with compliance behavior, freely available and pre-cleaned by the euets.info project — and linkable to firms. GHGRP's regulatory risk is real; download and archive now. CDP is widely misdescribed as "public" — the corporate dataset is not free, even for academics.

---

## D. Energy

| Dataset | Provider / URL | Access | Unit; span | Status |
|---|---|---|---|---|
| EIA open data | eia.gov/opendata (API v2, free key) + bulk | Free-reg (API key) | Prices, generation, consumption, SEDS; US, state/plant/utility; decades | ✅ (stable) |
| EIA-860 / EIA-923 / EIA-861 | eia.gov/electricity/data | Open | Generator-level capacity & characteristics (860); plant-month generation & fuel (923); **utility-level sales, revenues, customer counts, reliability (SAIDI/SAIFI) (861)**; 1990s–present | ✅ (stable) |
| FERC Form 1 utility financials | FERC eForms/eCollection (XBRL since 2021); historical FoxPro files | Open | Utility-year regulated financial statements; 1994–present | ✅ |
| **PUDL (Catalyst Cooperative)** | data.catalyst.coop; catalystcoop.pudl (Python); nightly-built SQLite/Parquet | Open | Cleaned, **ID-linked FERC Form 1 + EIA-860/861/923 + EPA CEMS hourly emissions**; US | ✅ |
| EPA CAMD/CEMS | campd.epa.gov | Open | Plant-hour emissions & generation for fossil units; 1995–present; US | ✅ (stable) |
| ENTSO-E Transparency Platform | transparency.entsoe.eu | Free-reg (+ free API token) | Bidding-zone hourly load, generation by fuel, cross-border flows, day-ahead prices; 2015–present; Europe | ✅ (stable) |
| GB: Elexon Insights (BMRS) | bmrs.elexon.co.uk + developer.data.elexon.co.uk | Open API | Settlement-period system & balancing-mechanism data; GB | ✅ |
| GB: NESO Data Portal | neso.energy/data-portal (CKAN, API) | Open | System operator datasets (demand, carbon intensity, constraints); GB | ✅ |
| Ofgem data portal | ofgem.gov.uk/energy-data-and-research/data-portal | Open | Retail market indicators: prices/price cap, **prepayment meters, debt & arrears, disconnections**; GB | ✅ (stable) |
| IRENA | IRENASTAT (pxweb.irena.org); renewable cost database | Open | Country-year capacity/generation/costs; global | ✅ (stable) |
| IEA | iea.org/data-and-statistics | **Mostly paid**; selected free datasets (monthly electricity statistics, some country/CO2 data) | Country-level; global | 🟡 free tier limited |
| Low Carbon London smart meter | London Datastore — data.london.gov.uk ("SmartMeter Energy Consumption Data in London Households") | Open | **Half-hourly electricity for ~5,567 households, 2011–2014**, incl. dynamic ToU trial arm; London | ✅ (stable) |
| Pecan Street Dataport | dataport.pecanstreet.org | **Free university licence** (students/faculty/staff of 4-year institutions), paid tiers for full library | 1-min–1-sec circuit-level electricity + PV/EV for ~1,000 instrumented US homes (Austin core), ~2012–present | ✅ |
| UK SERL smart meter | serl.ac.uk via UK Data Service (SN 8666) | **Secure** — DEA-accredited researchers, approved projects, Safe Researcher training, UK academics | Half-hourly gas+electricity, ~13,000 GB households + survey/EPC context; 2019–present | ✅ |
| Irish CER Smart Metering Trial | ISSDA (ucd.ie/issda) | Free-reg (application form) | Half-hourly, ~5,000 homes/SMEs, 2009–2010; Ireland | 🟡 (long-stable; not re-fetched) |
| **UK Energy Performance Certificates** | **get-energy-performance-data.communities.gov.uk** (replaced epc.opendatacommunities.org on 30 May 2026) | Free-reg (GOV.UK One Login); CSV bulk + API | Certificate-level: **address-level dwelling/building energy ratings, ~29M certificates**, England & Wales (Scotland separate: statistics.gov.scot); site documents coverage from 2012 onward (older lodgements from 2008 existed in prior platform — verify span on download) | ✅ |
| EU EPC equivalents | Per-member-state registers (e.g., NL EP-Online, DK, FR ADEME DPE open data); EU Building Stock Observatory | Open in several countries (FR ADEME DPE is fully open) | Certificate-level; varies | 🟡 country-by-country |
| Sub-regional fuel poverty | DESNZ — gov.uk "Sub-regional fuel poverty data" | Open | **LSOA-level** fuel-poverty rates, annual; England | ✅ (stable) |
| EU energy poverty | EU-SILC indicators (inability to keep home warm, **arrears on utility bills**); Energy Poverty Advisory Hub indicators | Open (aggregates); microdata via Eurostat research access | Country/region; 2004–present | ✅ (stable) |

**Notes:** For utility-credit work, **PUDL** removes the single biggest friction (FERC↔EIA entity matching) and is itself citable. FERC Form 1 gives income statements, balance sheets, and plant accounts for regulated utilities — a free "Compustat for utilities." The UK EPC register is one of the largest open building-level datasets in the world; note the **platform migration in May 2026** (old epc.opendatacommunities.org links in papers are now dead — cite the new service).

---

## E. Firm-Level Financials & Text

| Dataset | Provider / URL | Access | Unit; span | Status |
|---|---|---|---|---|
| SEC EDGAR | sec.gov/cgi-bin/browse-edgar; **XBRL Financial Statement Data Sets** (quarterly ZIPs); companyfacts API (data.sec.gov); full-text search (efts.sec.gov) | Open (rate limits, declare User-Agent) | Filing/company-quarter; XBRL sets 2009–present, full text 2001–present; US registrants + FPIs | ✅ (stable) |
| Companies House bulk | download.companieshouse.gov.uk — **Free Accounts Data Product** (daily/monthly iXBRL ZIPs), Basic Company Data snapshot, PSC data; free REST API | Open | Company accounts (iXBRL, ~75% of ~2.2M annual filings are electronic); UK; daily files retained 60 days, monthly archives per year | ✅ |
| GLEIF LEI + relationships | gleif.org — Golden Copy files, Level 2 "who owns whom" (RR), BIC/ISIN mappings | Open | Entity-level, ~2.7M LEIs, daily; global | ✅ (stable) |
| ORBIS-free alternatives | EDGAR entities; GLEIF; national registers (Companies House, French RNE/INPI open, etc.); OpenCorporates (API terms have tightened — verify before relying) | Open/mixed | Varies | 🟡 |
| Earnings call transcripts | Motley Fool (fool.com/earnings-call-transcripts, 2007–present); Kaggle scrape `tpotterer/motley-fool-scraped-earnings-call-transcripts` (~18,755 calls); Strux dataset (11,950 calls 2017–2024, struxdata.github.io); MAEC dataset (GitHub) | Open/free-reg; **no licensed bulk archive is free** — scraped corpora carry ToS/republication risk for journals | Call-level text; mostly US large caps | 🟡 use with licence caution |
| Patents | **USPTO Open Data Portal (data.uspto.gov)** — PatentsView migrated there 20 March 2026, downloads current through Dec 2025; Google Patents Public Datasets (BigQuery); EPO PATSTAT (**paid**); green patents via CPC Y02/Y04S codes | Open (USPTO, Google); paid (PATSTAT) | Patent/inventor/assignee-level; 1976–present (US) | ✅ |

**Notes:** EDGAR XBRL + full-text search supports both structured credit-relevant financials and climate-disclosure text mining at zero cost. Companies House iXBRL is the only G7-scale open corporate accounts filing set including **private SMEs** — parsing is nontrivial (unaudited small-company accounts, minimum-tagging), which is precisely why it is underused.

---

## F. Household / Consumer

| Dataset | Provider / URL | Access | Unit; span | Status |
|---|---|---|---|---|
| Survey of Consumer Finances | Federal Reserve — federalreserve.gov/econres/scfindex.htm | Open | Household-level, triennial 1989–2022 (2025 wave in field; public data expected ~2027); US | ✅ (stable) |
| NY Fed Consumer Credit Panel (Equifax) | newyorkfed.org/microeconomics | **Microdata restricted to Fed researchers/coauthors** (contractual); public = aggregated Quarterly Report on Household Debt & Credit + Data Bank | Individual-quarter (restricted); US | ✅ (restriction confirmed) |
| CFPB Consumer Credit Panel | CFPB internal | **Not public**; outputs via "Consumer Credit Trends" dashboards and research reports only | — | ✅ (restriction confirmed) |
| Understanding Society (UKHLS) | UK Data Service — SN 6614 (End User Licence, free registration); geographic linkage under Special Licence/Secure | Household/individual panel, ~40k households, 2009–present; UK; includes finances, arrears, energy items | Free-reg (EUL) | ✅ (stable) |
| EU-SILC | Eurostat — aggregates open; **microdata free for recognized research entities via application** | Household/individual, annual 2004–present; EU; income, deprivation, **arrears on utility bills**, ability to keep home warm | Academic (application) | ✅ (stable) |
| Wealth and Assets Survey | ONS via UK Data Service (SN 7215) | Free-reg (EUL) | Household panel, 2006–present; GB; assets, debts, arrears | ✅ (stable) |
| **Utility Disconnections Dashboard** | IU/Penn Energy Justice Lab — utilitydisconnections.org / energyjustice.indiana.edu | Open (data + graphics downloadable) | Electric & gas shut-offs for **330+ utilities in 42 states + DC**, monthly-ish, by service territory and **ZIP where available**; updated through early 2026 | ✅ |
| Eurostat general | ec.europa.eu/eurostat | Open (API) | Regional (NUTS) energy prices, poverty, housing; EU | ✅ (stable) |

**Notes:** True consumer credit-bureau microdata is **not public anywhere** — plan household-level papers around surveys (SCF, UKHLS, EU-SILC) or around the disconnections/arrears margin, where the Energy Justice Lab data is a genuinely novel, public, and underexploited outcome variable (energy-payment distress as "credit" behavior).

---

## G. ESG / Sustainability Scores

| Source | What is actually free | Status |
|---|---|---|
| Sustainalytics via Yahoo Finance | Company ESG Risk Score + E/S/G components visible per ticker (finance.yahoo.com/quote/TICKER/sustainability). **Point-in-time snapshot only, no history; bulk scraping violates ToS** — journals increasingly ask about licence | ✅ (still live, data updated Oct 2025 per pages) |
| MSCI ESG Ratings & Climate Search Tool | Letter rating (AAA–CCC), Implied Temperature Rise, decarbonization targets for ~2,900 ACWI constituents; lookup only, **no bulk download, no history** | ✅ |
| LSEG (Refinitiv) ESG | **Not free** (terminal/licence) | ✅ |
| S&P Global ESG scores | Free single-company lookup on spglobal.com; no bulk | 🟡 |
| CDP scores | Company A–D scores searchable free; underlying responses paid (see C) | ✅ |
| **TPI (Transition Pathway Initiative)** | Full company-level Management Quality and Carbon Performance dataset downloadable free (transitionpathwayinitiative.org) | 🟡 (long-standing policy; re-verify at download) |
| SBTi | Companies-taking-action list (targets, status) free CSV | 🟡 |
| ESG divergence replication data | Berg–Kölbel–Rigobon "Aggregate Confusion" (Rev. Finance 2022): **inputs are proprietary ratings — no public replication file**. Public snapshots (Kaggle S&P500 ESG scrapes, KnowESG) exist but are unversioned and unsuitable as primary Q1 data | ✅ (absence confirmed) |

**Bottom line:** there is **no free, bulk, historical, research-grade ESG ratings panel**. Q1-viable public strategies: (i) TPI/SBTi/CDP-score public layers; (ii) construct disclosure-based measures from EDGAR/Companies House text; (iii) use emissions data (GHGRP, EUTL, Climate TRACE) instead of ratings.

---

## H. Benchmark ML Credit Datasets

| Dataset | Source | Size / vintage | Q1 verdict |
|---|---|---|---|
| German Credit (Statlog) | UCI ML Repository | 1,000 obs; 1994 | **Saturated/stale.** Toy only; fine as one of several benchmarks in a methods paper, never the contribution |
| Taiwan credit-card default | UCI (Yeh & Lien 2009) | 30,000 obs; 2005 | Saturated; same verdict |
| Give Me Some Credit | Kaggle (2011) | 150k obs | Saturated |
| Home Credit Default Risk | Kaggle (2018) | 307k apps, relational tables | Heavily mined but still citable for relational/feature-learning methods |
| **Home Credit — Credit Risk Model Stability** | Kaggle (2024 competition) | Large, weekly-indexed panel; gini-stability metric | **Freshest public benchmark**; temporal-stability framing aligns with model-risk literature — usable in Q1 methods papers now |
| PAKDD 2009/2010 credit | Competition archives | Brazilian credit; links unreliable | ⚠️ availability poor — avoid as a load-bearing dataset |
| FICO HELOC (xML Challenge) | FICO community (free-reg) | ~10k obs | Standard in explainability papers; small but accepted |
| Fannie/Freddie loan performance | See A | 50M+ loans | **The credible route for Q1 ML-in-credit work: scale, time structure, real losses, public** |

For Q1 methods papers, the pattern that survives review is: 1–2 stale benchmarks for comparability + one modern large-scale public dataset (Fannie/Freddie, SBA, or Home Credit 2024) as the substantive testbed.

---

## Top 10 Highest-Leverage Datasets

1. **Fannie Mae + Freddie Mac loan performance** — ~100M loans with monthly performance and realized losses, free, refreshed quarterly; the only public data supporting genuine PD/LGD modeling at scale. Climate linkage via 3-digit ZIP/state/month.
2. **HMDA LAR** — census-tract mortgage application universe; the linchpin for any US spatial climate-credit design.
3. **OpenFEMA NFIP policies + claims (v2)** — insurance take-up *and* realized flood losses at tract/ZIP; monthly updates; still underused relative to its richness.
4. **FEMA National Risk Index** — standardized 18-hazard expected-annual-loss at tract level; the natural treatment/exposure variable for A×B linkages.
5. **SBA 7(a)/504 FOIA loan-level data** — 35 years of small-business loans **with defaults and ZIP/NAICS**, no registration; far less mined than mortgage data.
6. **UK EPC bulk register** (new: get-energy-performance-data.communities.gov.uk) — tens of millions of address-level energy-efficiency records, England & Wales, free; pairs with open UK property and firm registers.
7. **EU ETS EUTL (via euets.info)** — installation-level verified emissions, allocations, and compliance since 2005 for the regulated census of European emitters; firm-linkable.
8. **SEC 17g-7 NRSRO rating history files + ESMA CEREP/ERP** — free action-level credit-ratings histories that most researchers don't know exist; the XBRL friction is the moat.
9. **Climate TRACE** — independent asset-level global emissions with ownership data; enables validation-of-disclosure papers (vs. GHGRP/EUTL) and coverage of non-disclosing firms.
10. **PUDL (FERC Form 1 × EIA-860/861/923 × EPA CEMS, pre-linked)** — free utility financial statements joined to physical generation assets: the complete ingredients for utility transition-risk and credit-quality research.

*Honorable mentions:* NGFS Phase 5 scenarios (free, guest login), CFPB complaints (text + geography), IU Utility Disconnections Dashboard, Companies House iXBRL accounts, DESNZ LSOA fuel poverty.

---

## Five High-Value Linkages for Novel Papers

1. **HMDA × FEMA NRI × NFIP policies (census tract).** Do lenders price or ration un(der)insured physical risk? Tract-level approval/denial, rate spreads, and securitization channel vs. hazard EAL, *conditioning on insurance take-up* from NFIP policies — the take-up margin is what most existing papers (post-Ouazad–Kahn) omit. Extension: interact with 2021+ NFIP Risk Rating 2.0 premium shocks as quasi-experiment.
2. **Fannie/Freddie loan performance × NOAA Storm Events / OpenFEMA disaster declarations (3-digit ZIP × month).** Event-study of delinquency→cure→modification→loss severity after disasters, heterogenous by borrower leverage and flood-insurance regime; the public files' loss-severity fields allow *LGD*, not just PD — rare in climate-credit work. ML angle: stability of default models through disaster regimes (ties to Home Credit 2024 "stability" framing).
3. **UK EPC × Companies House iXBRL accounts (address/postcode + company matching on non-domestic EPCs).** Energy efficiency of a firm's premises vs. its financial health, credit events (insolvency filings, late filing, strike-offs) and energy-price-shock exposure (2022 crisis as treatment). Nobody has built this panel publicly; both sides are open and UK-complete. Household variant: EPC × DESNZ LSOA fuel poverty × UKHLS arrears.
4. **EUTL × GLEIF/ORBIS-free firm identifiers × ESMA ratings (CEREP/ERP) or EDW loan data.** Carbon compliance positions (free-allocation shortfalls, allowance purchases) as firm-level transition-risk exposure, mapped into credit outcomes: rating actions, SME loan performance (if EDW access is secured), or bond spreads via TRACE academic. Cross-validation twist: EUTL/GHGRP self-reports vs. **Climate TRACE** satellite-based estimates → a measurable "emissions misreporting" variable and its credit pricing.
5. **SBA 7(a)/504 defaults × FEMA NRI / disaster declarations / IU utility disconnections (ZIP × NAICS × month).** Small-business credit risk under physical climate shocks and energy-cost stress — small-business climate-credit is nearly untouched relative to mortgages, the default outcome is observed, and everything is public without registration. Add energy-price heterogeneity via EIA state electricity/gas prices.

---

## Cross-Cutting Caveats

- **US federal data risk (2025–26):** NOAA billion-dollar disasters retired (May 2025); EPA proposed rescinding GHGRP (Sept 2025, not yet finalized as of this writing); other agency products are being consolidated. **Archive local copies immediately** and note DataLumos/EDGI mirrors in replication packages.
- **Platform migrations:** UK EPC moved to get-energy-performance-data.communities.gov.uk (May 2026); PatentsView moved to USPTO Open Data Portal (March 2026); Fannie Mae data moved into Data Dynamics. Cite current URLs.
- **"Public" ≠ scrapable:** Yahoo/MSCI ESG lookups and Motley Fool transcripts are viewable free but bulk collection sits in a ToS gray zone journals increasingly probe. Prefer datasets with explicit licences.
- **Not verified this session:** exact EDW academic fee terms; IEA free-tier boundaries; TPI/SBTi current download mechanics; ISSDA CER trial process; OpenCorporates API terms; whether the UF-hosted LoPucki BRD has resumed updates. Each is flagged 🟡 above and should be confirmed before proposal submission.
