# UK-17 (CR-2): The Price of a Fresh Start: What a £90 Fee Reveals About the Demand for Debt Relief

Candidate code CR-2 (NEXT-WAVE-CREDIT.md) · Pillar: credit risk, consumer segment · Tier 1
Identification risk: low (the sharpest natural experiments in the wave) · Status: G0 scaffold + Stage-0 run 2026-07-20
Target ladder: Journal of Banking and Finance -> Journal of Financial Stability -> Fiscal Studies (policy variant).
Short first result (the elasticity number) -> Finance Research Letters.

## The gap

On 6 April 2024 England and Wales abolished the £90 Debt Relief Order fee; DRO volumes
jumped roughly 78% within weeks and successive monthly records followed. In June 2024 the
debt ceiling rose from £30,000 to £50,000 and the vehicle exemption from £2,000 to £4,000;
June 2021 had already widened criteria; February 2023 added DRO hubs; the FCA separately
banned debt-packager referral fees (in force October 2023), rewiring the IVA acquisition
funnel. This is a suite of sharp, dated, national policy discontinuities on a
monthly-published outcome, and no economics paper exploits any of them. The US literature
(liquidity constraints and bankruptcy filing) established that access costs gate debt
relief; the UK ran the clean experiment of setting the price to zero, with a substitution
margin across three instruments (bankruptcy, DRO, IVA) the US does not have. The IVA side
adds an untouched industrial-organisation layer: the Insolvency Service publishes
provider-level IVA registrations, so the "IVA factory" market structure is measurable from
official statistics.

## Research questions

- RQ1: What is the fee elasticity of debt-relief take-up? Decompose the post-April-2024
  surge into acceleration (timing), substitution (from bankruptcy, IVA, informal
  arrangement) and genuinely new relief (net entry).
- RQ2: Who was priced out? Use the annual local-authority-level insolvency data crossed
  with the English IMD to test whether fee abolition disproportionately raised take-up in
  deprived areas (the distributional question the £90 fee posed by construction).
- RQ3: Does instrument mix respond to supply-side incentives: did the debt-packager
  referral ban and the DRO reforms shift the DRO/IVA boundary, and do high-volume IVA
  providers show systematically different termination outcomes (provider-level analysis,
  scoped to what the publication supports; see Stage-0 note on provider-level
  terminations)?
- RQ4: What does the reform sequence imply for the "missing bankruptcies" question: is
  measured insolvency an outcome of distress or of the fee and eligibility menu (a
  measurement-validity result for every study that uses insolvency counts as a distress
  proxy, including this programme's own UK papers)?

## Lead datasets (all open, no registration; verified live 2026-07-20)

- Insolvency Service Individual Insolvency Statistics, monthly: long-run CSV, monthly
  2000-01 to 2026-06, England and Wales, by instrument (bankruptcy, DRO, IVA), seasonally
  adjusted and not, plus creditor/debtor bankruptcy split and Breathing Space
  (standard/mental-health) monthly counts. Licence OGL v3.
  https://www.gov.uk/government/statistics/individual-insolvencies-june-2026
- Individual Insolvencies by Location, England and Wales, 2015 to 2025: annual counts and
  rates per 10,000 adults by local authority, per instrument (Tables 1a to 5b, including
  DRO Table 3a/3b and Breathing Space Table 5a/5b); companion ward, constituency and
  age/gender files in the same release. Licence OGL v3.
  https://www.gov.uk/government/statistics/individual-insolvencies-by-location-age-and-gender-england-and-wales-2025
- Individual Voluntary Arrangements: Outcomes and Providers 2025: annual official
  statistics; Table 3 gives new IVA registrations by firm 2015 to 2025; Tables 1 and 2
  give status and cumulative termination rates by registration year. Licence OGL v3.
  https://www.gov.uk/government/statistics/individual-voluntary-arrangements-outcomes-and-providers-2025
- English Index of Multiple Deprivation 2019, File 10 local authority district summaries
  (lower-tier), for the deprivation cross. Licence OGL v3.
  https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019
- Breathing Space monthly statistics: confirmed present inside the monthly long-run CSV
  (total, standard, mental-health), May 2021 onwards.

## Nearest neighbours and the delta

1. Gross, Notowidigdo and Wang (2014), Review of Economics and Statistics (liquidity
   constraints and consumer bankruptcy: tax-rebate evidence): access costs gate filing.
   Delta: they infer the fee margin from liquidity shocks; the UK abolished the fee
   outright, direct price variation, plus a multi-instrument substitution margin and a
   provider-level supply side.
2. Spooner (2025), Journal of Law and Society, on geographical variation in access to
   debt relief in England. Delta: law-journal and descriptive-geographic; no causal
   exploitation of the 2024 reforms, no elasticity, no provider IO, no credit-risk
   framing.
3. Insolvency Service post-implementation review (2025-26) confirming the reforms widened
   access. Delta: official evaluation, not identification; event-time decomposition,
   distributional incidence and substitution none of it attempts.

## Method sketch

Interrupted time-series / event-time analysis on monthly counts by instrument around the
five dated reforms (June 2021 criteria widening, February 2023 DRO hubs, October 2023
debt-packager referral ban in force, 6 April 2024 fee abolition, 28 June 2024 ceiling and
vehicle-limit rise); synthetic counterfactual from pre-period seasonal structure (Scotland
and Northern Ireland as institutional comparators, different insolvency regimes, treated
carefully); LA-level long-difference around April 2024 crossed with IMD quintile;
provider-level registration analysis from the IVA publication; explicit
acceleration-versus-net-entry bounding (the abstract-carrying statistic, stress-tested
first against seasonality and the June 2024 ceiling change, per G2 discipline; the clean
fee-only window is April to June 2024).

## Guardrails (programme rules, all inherited)

- Public data only, no registration, no scraping behind walls; every source in
  DATA-MANIFEST.md with URL, hash and licence.
- Measurement-first: the paper's product is the decomposition and the elasticity, not a
  structural causal claim; the fee abolition is a price change on the observed menu.
- The abstract-carrying statistic (acceleration vs net entry) is named and attacked first
  at G2: seasonality, the June 2024 ceiling confound (only April to June 2024 is
  fee-only), Breathing Space recomposition, and the administrative-system change of
  November 2025 (registration backlog note in the IVA publication).
- MDE reported for every null claim.
- Class-conditional discipline where rare events appear (LA-level low-count suppression
  is handled explicitly; no marginal-metric flattering).
- LA join honesty: IMD 2019 uses 2019 LADs; the insolvency location tables use current
  boundaries; the join is audited and the match rate printed, England only (IMD does not
  cover Wales).
- Provider IO honesty: provider-level registrations are published; provider-level
  termination rates are not in the 2025 edition (aggregate cumulative termination rates
  only); RQ3 is scoped to registrations concentration plus aggregate termination cohorts
  unless earlier editions add firm-level outcomes.
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md the
  single source of truth; independent QA audit before manuscript numbers (G2).
- House style: 0 em dashes, British spelling, no bold or italic emphasis, verified
  references, three-referee red team and revisions (G5).

## Stage gates

G0 scaffold (this file) -> G1 data-real (all lead tables downloaded, loaded and
manifested; Stage-0 checks run on the real data) -> G2 results-real (pipeline plus QA
audit; the abstract-carrying statistic named and attacked first) -> G3 draft (references
verified, nearest-neighbour delta stated) -> G4 .docx (shared converter, native OMML) ->
G5 red-teamed and revised. Then: commentary and programme report updated.
