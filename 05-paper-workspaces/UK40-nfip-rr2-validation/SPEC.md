# UK-40. Repricing the Flood: Did Risk Rating 2.0 Buy Predictive Accuracy?

Candidate code GC-3 (wave 3 climate global scout). Axis: physical risk / insurance.
Tier 1-2. Identification risk: low-moderate (validation design, no causal claim).
Status: SCAFFOLD (G0) plus Stage-0 gate run. Added 2026-07-23.
Working title: "Repricing the Flood: A Claims-Side Backtest of the Largest Climate Risk
Repricing in Public Insurance".
Countries: US. Target ladder: Journal of Financial Stability, then Journal of Banking and
Finance, then Climate Policy (Nature Sustainability only if the RQ3 distributional result
is strong and clean; not planned for).

## The gap

Between October 2021 and April 2022 FEMA replaced the NFIP's 50-year-old zone-based
rating with Risk Rating 2.0, repricing about 4.7 million policies onto property-level
modelled risk, the largest actuarial climate-risk repricing ever executed by a public
institution. The ensuing literature studies its effects on take-up, affordability and
housing markets. Nobody has asked the prior question: did the new prices actually track
realised risk? Five loss years (2022-2026, including Ian, Idalia, Helene and Milton) have
now accrued on OpenFEMA's open claims register. The paper is the first public claims-side
validation: does the RR2.0 premium, as a risk score, rank realised claim frequency and
severity better than the legacy rating it replaced, and for whom?

## Research questions

- RQ1: Using the phase-in overlap (legacy-rated and RR2.0-rated policies coexisting in
  the same years and places during the renewal transition), does the RR2.0 premium
  ordering predict realised 2022-2026 claim incidence and severity better than the legacy
  premium/zone ordering, within fine geography?
- RQ2: Where does the repricing add discrimination: inland pluvial and outside-SFHA risk
  (RR2.0's stated rationale) versus coastal surge, and where does it not?
- RQ3: Distributional validation: did repricing move premiums toward realised risk
  uniformly, or does premium-to-realised-loss alignment differ across income and
  social-vulnerability strata (CDC SVI, census tract), the equity question asked with
  realisations rather than modelled risk?
- RQ4: What does the validated (or refuted) premium signal imply for the mortgage-credit
  literature consuming NFIP premiums as a risk shock (the Keys-Mulder class of designs),
  a measurement-validity service result.

## Lead datasets

- OpenFEMA FIMA NFIP Redacted Policies v2: about 73.6 million policy-year records (live
  count printed at Stage-0), fields including totalInsurancePremiumOfThePolicy,
  rateMethod, policyEffectiveDate, policyTerminationDate, censusTract, countyCode,
  propertyState, ratedFloodZone, coverage amounts. Open API and CSV, no registration,
  standing OpenFEMA open-data terms (US Government public domain). fema.gov HTML pages
  block naive fetchers (HTTP 403 logged in the wave-3 scout session); the documented API
  endpoints are the route and they respond to polite programmatic requests.
- OpenFEMA FIMA NFIP Redacted Claims v2: about 2.7 million claim records, paid building
  and contents amounts, date and year of loss, flood zone, geography to census tract with
  rounded coordinates, and a floodEvent label for named events. Same access route.
- Covariates at build stage: FEMA National Risk Index, CDC SVI, census tract shapefiles
  (all open, not required at Stage-0).
- Version note (Stage-0 finding): both v2 datasets are deprecated, frozen as of 1 June
  2026 and removed by 15 October 2026, superseded by NFIP Redacted Policies v3 and NFIP
  Redacted Claims v3 (FIMA prefix dropped). The G1 build targets the v3 endpoints and
  re-confirms rateMethod and premium semantics there before any pull.

## Nearest neighbours and the delta

1. Keys and Mulder (NBER, 2020-2024) and Ge et al.: RR2.0 and premium effects on
   take-up, housing prices, mortgage outcomes. Delta: they treat the premium as the
   shock; UK-40 validates the premium against realised claims, the input-validity
   question their designs assume away.
2. Wing et al. and the flood-model validation literature (Nature Sustainability, NCC):
   validate hazard models against claims, not the deployed premium schedule. Delta: the
   regulatory price, not the research model, is the object; the phase-in overlap is the
   design.
3. GAO, FEMA OIG and CRS reviews of RR2.0: process and affordability audits; no
   claims-side predictive validation located in the scout session (interrupted sweep;
   full G3 search mandatory, including actuarial venues Variance and NAAJ where a
   FEMA-adjacent validation could plausibly appear first).
4. Programme boundary: Proposal 16 (take-up to credit supply) and Proposal 1 (LGD) are
   consumers of this register, not validators of the price; UK-40 feeds both.

## The pre-specified attack (from the scout file, binding at G2)

The abstract-carrying statistic is the discrimination gain (or absence): RR2.0 versus
legacy ranking performance on realised claims. The two obvious confounds are attacked
before any construction defence:

1. Selection into rating regime. During phase-in, which policies are RR2.0-rated is not
   random (new policies first, renewals staggered, and repriced households selectively
   lapse). The design must compare within geography-by-cohort cells, model the lapse
   margin explicitly, and pre-specify the comparison population. The take-up literature
   documents exactly this margin; it is the confound, not a nuisance.
2. Event concentration. 2022-2026 losses are dominated by a handful of hurricanes.
   Leave-one-event-out (Ian, Helene, Milton) and cluster-by-event inference are
   pre-registered as the first robustness pass, and the headline must survive the
   deletion of the single largest event or be stated as event-conditional.

Class-conditional discipline throughout: claim incidence is a rare event (about 1 percent
per year); marginal accuracy metrics would flatter. Evaluation is on the claim class,
with MDE floors reported for every null.

## Method sketch

Build policy-year by claims joined panels at census-tract-by-cohort resolution (no stable
property key exists in the redacted data; the design is cell-level). Discrimination and
calibration of premium-as-risk-score by rating regime (rank and lift on the claim class,
severity regressions); difference-in-discrimination across the phase-in overlap;
heterogeneity by hazard type and SVI; the RQ4 service tables. Released artefact: full
build recipe plus tract-level validation aggregates (the rows are open data, so
aggregates ship freely).

## Guardrails (programme rules, all inherited)

- Public data only; no accounts, no walls, no CAPTCHA bypass. The API endpoints are used
  with polite identifying headers; any block is documented, not worked around.
- Downloads capped at about 2 GB; the Stage-0 sample panel is state-sampled (South
  Carolina, seed 0) and the full build will proceed state-by-state with column selection.
- Raw payloads under data/raw/ (gitignored) with MANIFEST.md recording source URL,
  retrieval date, bytes, sha256, licence, coverage.
- Every number from a deterministic, seeded Python pipeline in the shared venv; SEED=0;
  RESULTS.md is the single source of truth.
- Measurement and validation altitude only: no causal effect claims about the repricing;
  the paper scores a deployed price against realised outcomes.
- MDE reporting mandatory for any null; class-conditional evaluation on the claim class;
  leave-one-event-out pre-registered.
- House style: 0 em dashes, British spelling, no emphasis, verified references, three
  referee red team before submission, .docx deliverable via the shared converter.

## Stage gates

- G0 scaffold: this file, folder structure in place.
- Stage-0 gate (this session, before any build): the five named identification checks on
  live OpenFEMA data. (1) Policies v2 field semantics from the official data dictionary:
  does a rateMethod code identify Risk Rating 2.0 policies, and from what date;
  (2) Claims v2 coverage through the 2024-25 loss years (Ian, Helene, Milton present);
  (3) join keys between policies and claims and at what granularity; (4) counts of RR2.0
  versus legacy policies by year, claims by year, and whether the phase-in overlap window
  has both regimes at scale simultaneously; (5) a seeded one-state sample panel proving
  the premium-versus-realised-claims confrontation computes. Honest verdict PASS /
  MARGINAL / BLOCKED / FAIL in STAGE0.md.
- G1 data-real: full state-by-state policy and claims pull with column selection under
  the byte cap, exposure-day weighting, manifest complete; NRI, SVI, shapefiles joined.
- G2 results-real: the abstract-carrying statistic (difference in claim-class
  discrimination between regimes in the overlap window) computed and attacked first via
  the two pre-specified confounds; QA audit; RESULTS.md populated.
- G3 draft: full manuscript; mandatory nearest-neighbour re-scan including actuarial
  venues (binding per WAVE3-INDEX); reference verification pass.
- G4 formatted .docx via the shared converter plus visual abstract.
- G5 red-teamed by three referee personas for the Journal of Financial Stability;
  response-to-reviewers documented; only then submission-ready.

## Honest risk (from the scout file)

Redaction may make the effective analysis cell coarser than the pricing signal, biasing
toward a null whose MDE must then be front-and-centre. The phase-in selection margin may
not be fully controllable with public fields, in which case the paper retreats to
descriptive premium-versus-loss alignment by regime (still publishable, less sharp).
Five loss years against a catastrophe-driven loss distribution is a short window and the
event-conditional caveat may end up carrying the abstract. The actuarial-venue novelty
sweep is genuinely outstanding.
