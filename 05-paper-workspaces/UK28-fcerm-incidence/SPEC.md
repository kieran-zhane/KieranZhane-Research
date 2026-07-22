# UK-28 — Grant-in-Aid and the Geography of Protection: A Scheme-Level Audit of England's £7.9bn Flood-Defence Programme

**Candidate code SUS-4 · Pillar: sustainability (adaptation / distributional) · Tier 2 · Status: G1 Stage-0 run, verdict MARGINAL (re-scope required; see STAGE0.md) · Added 2026-07-21**
**Target ladder: Climate Policy -> Global Environmental Change -> Ecological Economics -> Regional Studies (spatial-policy framing).**
**Identification risk: moderate, and specifically CROWDING risk (the Environment Agency works flood-risk inequality internally); the delta is scoped narrowly with a withdraw-if condition at G3.**

## The gap
England is committing a record £7.9bn flood and coastal erosion capital programme
(840,000 properties, to 2035) allocated through a benefit-cost "partnership funding"
formula. The Environment Agency's own research establishes that deprived and coastal
communities are disproportionately exposed to flood risk; what is not independently
audited is whether the realised capital allocation across the roughly 2,000 individual
schemes actually flows to the exposed and the deprived, or whether the cost-benefit
funding rule is structurally regressive (large capital schemes are easiest to justify
where property values, and therefore avoided damages, are highest). The scheme-level
programme data is open, but it has not been joined to deprivation and hazard for a
procedural-justice audit of the new programme.

## Research questions
- RQ1: Across the scheme portfolio, is capital investment (and households protected per
  pound) progressive, flat, or regressive with respect to IMD, conditional on modelled
  flood-risk exposure?
- RQ2: Does the partnership-funding benefit-cost rule mechanically divert investment
  toward high-property-value catchments, leaving low-value but high-exposure (often
  coastal, often deprived) communities structurally underfunded?
- RQ3: Did the 2024 funding-formula reforms (stated emphasis on fairness) change the
  deprivation gradient of allocations relative to the prior programme?

## Lead datasets (all open; provenance in data/raw/DATA-MANIFEST.md)
- Environment Agency, Programme of FCERM schemes / capital programme (scheme-level:
  location, project type, households benefiting, funding source; annual March updates;
  environment.data.gov.uk / GOV.UK).
- English Indices of Deprivation at LSOA (MHCLG), for the deprivation gradient.
- EA flood-risk exposure data (Risk of Flooding from Rivers and Sea / NaFRA-derived
  open products) as the exposure control; aggregate/area products preferred over the
  full national raster (download cap).
- ONS lookups (LSOA to LAD, postcode/coordinate to LSOA) for the spatial join.

## Nearest neighbours and the delta
1. Environment Agency social-distribution analyses (2006; 2022 update) and the 2026
   "Tackling flood risk inequality" workstream: exposure- and policy-intent-focused.
   Delta: UK-28 is an independent econometric incidence audit of realised scheme-level
   capital allocation under the new £7.9bn programme and the 2024 formula reform.
2. Sayers et al. flood-disadvantage indices: vulnerability mapping, not an allocation
   audit. Delta: UK-28 audits where the money went, not where the risk is.
3. ONS "Investment in flood defences, UK": national accounting aggregate. Delta:
   scheme-level distributional incidence.

Withdraw-if condition (G3 recheck, the §3b discipline): if the EA or a third party has
published the specific realised-allocation incidence audit of the new programme by the
G3 nearest-neighbour recheck, this paper is withdrawn or repositioned.

## Approach and identification
Join the FCERM capital-programme scheme table to IMD at LSOA and to EA flood-risk
exposure for the exposure control. Concentration-curve / distributional-incidence
analysis of investment per exposed household by deprivation decile; a before/after
comparison of pre- and post-reform programme vintages for RQ3. Identification is a
distributional-incidence audit conditional on exposure, stated associationally: this
is a measurement paper first (the programme's proven altitude), not a causal claim
about the funding rule; RQ2 is a mechanism decomposition of the formula's arithmetic,
not a treatment effect.

## Guardrails (programme rules, all inherited)
- Public data only; no accounts, no walls; registration walls documented as user-side
  blockers.
- Measurement-first altitude; every associational claim stated as such.
- MDE reporting for any null (a "no gradient" finding carries a minimum detectable
  gradient, not a bare acceptance).
- Class-conditional / quantile-conditional reporting where the outcome is skewed
  (scheme funding is heavy-tailed: report incidence by decile and with concentration
  curves, never a single mean gradient).
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md
  is the single source of truth; independent QA audit before manuscript numbers.
- Rainfall-free design note: unlike SUS-3 there is no hydrological time-series
  confound, but the exposure control must be stated per-scheme and its vintage
  (which NaFRA generation) recorded.
- House style: 0 em dashes, British spelling, no bold/italic emphasis in docs,
  verified references (references/verified.csv), .docx via the shared converter.

## Stage gates
- G0 scaffold: this file.
- G1 data-real: scheme table, IMD, exposure product downloaded, loading in pandas,
  manifest written; Stage-0 identification checks pass on the real files (scheme
  location joinable to LSOA at a stated match rate; funding and households fields
  populated; programme vintage separable around the 2024 reform; exposed-household
  denominator observable).
- G2 results-real: pipeline + QA audit; the abstract-carrying statistic (the
  deprivation gradient of investment per exposed household) named and attacked first.
- G3 draft: references verified; nearest-neighbour delta restated; the withdraw-if
  crowding recheck run and documented.
- G4 .docx via the shared converter.
- G5 three-referee red team + revisions.

## Stage-0 checks (named, run by code/00_stage0.py against the real downloads)
1. Existence and load: the scheme-level programme file exists, loads in pandas, and
   the unit of observation is the individual scheme/project.
2. Scale: scheme count is in the vicinity of the claimed ~2,000 for the current
   programme (order-of-magnitude check, printed).
3. Fields: funding amount(s), households/properties benefiting, project type, and a
   location key are present, with printed non-null rates.
4. Join: the location key resolves to LSOA (directly, via coordinates, or via a
   published lookup) at a printed match rate; IMD decile attaches.
5. Vintage: a year/programme field separates pre- and post-2024-reform allocations
   (RQ3 is dead without it); printed counts per vintage.
6. Exposure: an open flood-exposure denominator (properties/households at risk by
   area) is observable at or aggregable to the join geography; printed coverage.

Verdict vocabulary: PASS / MARGINAL / BLOCKED / FAIL, written to results/stage0.json
and STAGE0.md with real printed numbers only.

## Stage-0 outcome (run 2026-07-21; verdict MARGINAL)
All six checks ran against real open downloads (see STAGE0.md, results/stage0.json).
Headline numbers: 617 active schemes carrying GBP 755.6m government investment with
100 per cent valid coordinates and 100 per cent IMD-decile attachment; 1211 completed
schemes carrying 350,491 homes better protected; a real investment gradient across
IMD deciles (most-deprived decile GBP 77.9m, least-deprived GBP 10.4m); an exposure
denominator of 2,455,362 properties at risk across 270,314 postcodes.

The design EXISTS for RQ1 but two written elements are not supported by the live
schema, forcing a re-scope carried into G1/G2:
- Funding lives only on active schemes and homes-better-protected only on completed
  schemes, on disjoint record sets with no shared key, so the specified per-scheme
  "investment per protected household" metric is not formable; it survives only as a
  decile-level pairing of two separate incidence curves.
- The live data exposes government investment only (grantInAid duplicates it); there
  are no partnership contributions, no avoided-damage benefit, and no benefit-cost
  ratio, so RQ2's structural-regressivity-of-the-funding-rule test is not available
  and must be recast as a descriptive investment-versus-exposure incidence.
- RQ3's before/after is observable on the outcome side (completed isPartOf separates
  the 2015-2023 and 2024-2025 programmes, 1067 vs 144 schemes) but only via a
  scheme-inception-year proxy on the funding side.
The withdraw-if crowding recheck at G3 remains mandatory before any manuscript build.
