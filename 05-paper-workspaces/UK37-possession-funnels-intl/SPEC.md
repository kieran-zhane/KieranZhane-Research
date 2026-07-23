# UK-37. Default Without Dispossession: Arrears-to-Possession Funnels in Four Legal Systems

Candidate codes W3A-3 (WAVE3-CREDIT-INTL.md) and W3R-3 (WAVE3-REPLICATION.md),
merged per WAVE3-INDEX.md. Axis: credit, international. Tier 1. Identification
risk: low-moderate (measurement). Status: G0 scaffold, Stage-0 gate run
2026-07-23; see STAGE0.md. Wave-3 first start: selected because every lead
dataset is claimed open today, and the Stage-0 gate exists to verify that
claim hard.

Working title: Arrears Without Possessions Is Not a British Anomaly: Conduct
Regulation and the Compression of Mortgage Enforcement in Four Jurisdictions,
2007-2026.

Target ladder: Journal of Financial Stability, then Journal of Banking and
Finance, then Journal of Housing Economics.

## Countries

Ireland, Spain, England and Wales (UK anchor from UK-16), United States
(judicial versus non-judicial states, Freddie Mac loan-level arm on disk).

## The gap

UK-16 established, for one country, that possession compression is a
regulated-book phenomenon: the scope-consistent compression factor on the UK
regulated book is 2.55 to 3.82 across cuts, while the non-regulated book
shows episode parity with 2009 (pooled factor 0.98). No paper puts the
arrears-to-dispossession funnels of several enforcement regimes side by side
on public data. Ireland is the developed-world extreme (Europe's largest
deep-arrears stock, repossession throttled by the Code of Conduct on
Mortgage Arrears and the 2011 Dunne judgment); Spain is the intermediate case
(2012 Code of Good Practice, the 2013 mortgage-law reforms after Aziz, and
successive moratoria); the US supplies both the uncompressed benchmark
(non-judicial states) and the decisive fourth cell (judicial states:
procedural friction without conduct regulation, which separates courts are
slow from regulation rewired the pipeline). Conditional on the same measured
arrears severity, the probability a household loses its home differs across
these systems by an amount no single-country study can see; enforcement
institutions, not arrears, determine dispossession, and the funnel table
quantifies by how much, per jurisdiction.

## Research questions

- RQ1: Conditional on arrears severity (90+ days and 720+ days), what are
  P(proceedings), P(order given proceedings), P(dispossession given order) in
  Ireland, England and Wales, Spain, and US judicial versus non-judicial
  states, 2007-2026?
- RQ2: Did the funnels converge across the GFC era and the 2022-25 shock; is
  forbearance a one-way institutional ratchet in every conduct-regulated
  system, and does the compression ordering follow the predicted
  conduct-regulation gradient (Ireland > UK regulated >= Spain > US judicial
  > US non-judicial, with the US judicial cell showing delay without
  severity-matched level compression)?
- RQ3: What does funnel compression buy and cost: resolution times and loss
  severities on the US loan-level leg against the accumulating deep-arrears
  stock on the Irish leg (the LGD translation regulators are not watching,
  UK-16's closing point internationalised).

## Lead datasets (Stage-0 status in STAGE0.md; provenance in data/raw/MANIFEST.md)

- Ireland, Central Bank of Ireland Residential Mortgage Arrears and
  Repossessions Statistics: quarterly 2009Q3 onward, PDH and BTL, banks and
  non-banks; arrears duration buckets (including over 720 days), legal
  proceedings, repossessions split by on-foot-of-order versus voluntary
  surrender, restructure types. Open CSV, CC BY 4.0, no registration.
- Ireland, Courts Service: annual possession-proceedings incoming and
  resolved counts by jurisdiction (Circuit Court, High Court), open CSV on
  data.courts.ie, 2017-2024; earlier years and orders-granted detail are
  annual-report grade (PDF), documented as a granularity limit.
- Spain, INE Estadistica sobre Ejecuciones Hipotecarias: quarterly
  foreclosure initiation certificates from the property registrars, 2014T1
  onward, by property type including habitual dwellings of natural persons;
  open CSV via the jaxiT3 interface.
- Spain, CGPJ judicial statistics (efecto de la crisis series): ejecuciones
  hipotecarias presented quarterly by TSJ from 2007T1; lanzamientos
  (evictions) practised, split by originating procedure (mortgage
  foreclosure versus urban-tenancy) from 2013T1. Open XLSX.
- United States: Freddie Mac SFLLD on disk (raw zips 1999-2025 plus the
  shared 50k-per-origination-quarter loan-level sample with state, severe
  delinquency, and terminal disposition fields); public judicial versus
  non-judicial state classification (Ghent and Kudlyak 2011, ambiguous
  states flagged and tested separately); FHFA Foreclosure Prevention and
  Refinance Report quarterly aggregates (open PDF).
- England and Wales anchor: UK-16's assembled series on disk (MoJ possession
  CSVs 1999-2026Q1, MLAR table 1.7 2007Q1-2026Q1, MHCLG historical tables),
  plus UK-16's computed compression factors and funnel matrices.

## Nearest neighbours and the delta

1. O'Malley (2021, Journal of Finance), The Impact of Repossession Risk on
   Mortgage Default: uses Ireland's Dunne-judgment enforcement lapse
   causally, on restricted CBI loan-level data. Delta: he identifies the
   moral-hazard response to one Irish enforcement lapse; this paper measures
   the full funnel, in four systems, on open data, with the LGD translation.
   (Citation venue and year to be re-verified at G3.)
2. US foreclosure-delay literature (Gerardi et al.; Mian, Sufi and Trebbi
   2015): judicial versus non-judicial contrasts within the US. Delta: the
   US gradient becomes one panel of a four-system comparison, and the Irish
   extreme anchors the institutional range.
3. UK-16 (in-programme, submission-ready): the UK funnel across three UK
   episodes. Delta: UK-37 holds the episode fixed and varies the
   jurisdiction; UK-16 holds the jurisdiction fixed and varies the episode.
   UK-37 reuses UK-16's assembled UK series and its G5 attack battery; it is
   a successor, not a duplicate.

G3 must additionally confirm no CBI in-house paper already does the
multi-jurisdiction funnel comparison, and re-run the full nearest-neighbour
search by topic and data source before any first claim.

## The pre-specified attack (from the scout files, binding at G2)

The abstract carries the matched-severity dispossession ratio across
jurisdictions. Attack first, before any construction defence:

1. Severity matching: arrears severity is not measured identically (MLAR
   uses arrears-balance as a share of loan balance, CBI uses days past due,
   SFLLD uses days past due, Spain has no public account-level arrears
   stock). Every compression factor is recomputed at matched arrears depth
   (90+ days and 720+ days or the nearest defensible crosswalk), the
   balance-to-days mapping is published with sensitivity bounds, and the
   matched-severity claim must survive the crosswalk.
2. Least-favourable scope cut: each country's factor is reported at its
   least favourable defensible definition (UK-16's 2.53 fell to 1.40 under
   this attack and survived; the same haircut is applied everywhere before
   any headline is written).
3. Stock composition: Ireland's deep-arrears stock is substantially
   GFC-legacy while UK and US flows are current-shock; the funnel is
   computed on entry cohorts, not on the standing stock, or the ratio
   measures history rather than enforcement. BTL versus PDH and
   recourse-regime composition shifts are tested as mechanical explanations.
4. Federal-programme windows: the US loan-level arm is re-run excluding
   GSE-policy windows (HAMP, COVID moratoria) so federal programme effects
   are not misread as state-institution effects.

## Method sketch

Per country, assemble the funnel (arrears stock by severity, proceedings
initiated, orders, completed dispossessions) 2007-2026 from the sources
above; compute UK-16's scope-consistent compression factor per
jurisdiction-era; overlay the dated institutional events (Dunne 2011, CCMA
revisions, Spain RDL 6/2012, RDL 27/2012, Ley 1/2013, the UK Pre-Action
Protocol and Mortgage Charter, COVID moratoria everywhere); the Freddie
microdata arm estimates discrete-time foreclosure hazards at matched
delinquency by state regime, the only place in the design where composition
is controlled at loan level; Irish shadow-stock accounting
(years-in-arrears distribution). Comparisons are ratios across eras within
each country's own consistently defined funnel, never levels across
countries. MDEs reported for every claimed null (US non-judicial parity is a
null claim). Released artefact: the harmonised four-system funnel panel and
severity crosswalk.

## Guardrails (programme rules, all inherited)

- Public data only; no registration, no login, no walls; a registration
  gate is a documented user-side blocker, never worked around.
- Everything computed in Python from the shared venv; SEED=0; downloads
  under data/raw/ with MANIFEST.md (URL, retrieval date, bytes, sha256,
  licence, coverage); non-English sources carry original field names and a
  translation mapping in the manifest.
- Measurement-first framing; institutional comparisons are descriptive
  contrasts, not treatment effects; no causal-identification headline.
- Definitional wedges are objects of study: Spain's INE series counts
  initiation certificates, not completions; Irish possession counts split
  across Circuit and High Court with coverage changes; CBI arrears buckets
  changed in 2012Q3 and 2019Q3; every splice is dated and tested, never
  pooled silently.
- Small-count discipline: possessions are the thin tail; counts always
  visible beside rates; exact or bootstrap inference at small n.
- MDE arithmetic for every null; least-favourable-cut abstract; house
  style: 0 em dashes, British spelling, no emphasis, .docx via the shared
  converter, verified references, three-referee red team before submission.

## Stage gates

- G0 scaffold: this file, workspace tree. DONE 2026-07-23.
- Stage-0 gate (pre-G1): the five named checks on real downloaded data:
  (1) Ireland CBI arrears including over-720-day buckets and Courts Service
  possession counts load, with year coverage and definitional continuity;
  (2) Spain INE ejecuciones and CGPJ series load, 2013-2014 definitional
  breaks located; (3) US judicial versus non-judicial classification joined
  to the on-disk Freddie panel's foreclosure outcomes plus FHFA aggregates;
  (4) England and Wales anchor from UK-16 outputs; (5) the four-system
  funnel table at the common annual grain with scope caveats stated.
  Verdict in STAGE0.md. DONE 2026-07-23.
- G1 data-real: all series re-pulled to their final vintages; FHFA PDF
  tables extracted to machine-readable form; judicial classification table
  pinned with primary sources; Irish annual-report possession-order counts
  transcribed with provenance; severity crosswalk drafted.
- G2 results-real: funnel matrices and compression factors computed; the
  named abstract statistic attacked per the four pre-specified attacks
  before any robustness appendix.
- G3 draft: full manuscript; mandatory nearest-neighbour re-scan (topic and
  data source); reference verification agent pass.
- G4 formatted: .docx via the shared converter; visual abstract; repo
  cleaned.
- G5 red team: three referee personas for Journal of Financial Stability;
  response-to-reviewers documented; only then submission-ready.
