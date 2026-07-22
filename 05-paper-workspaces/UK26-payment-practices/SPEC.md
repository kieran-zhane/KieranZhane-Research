# UK-26. Stretching the Chain: Mandated Payment-Practices Disclosure as a Corporate Distress Signal

Candidate code CR-6 (NEXT-WAVE-CREDIT.md) · Pillar: credit risk · Sector: SME/corporate trade credit
Tier 2 · Identification risk: moderate · Status: STAGE-0 PASSED (gate run 2026-07-20, verified 2026-07-21)
Target ladder: Journal of Banking and Finance -> Journal of Corporate Finance -> IRFA.

Working title: "Stretching the Chain: Do a Firm's Own Payment Practices Reveal Its
Distress? Evidence from the UK's Mandatory Disclosure Regime"

## The gap

Since April 2017, UK companies and LLPs above statutory size thresholds must report
twice yearly, on a public gov.uk service with full-CSV download, their average
days-to-pay, the share of invoices paid late, and their standard terms. The regime
exists because of Carillion-style payables stretching (120-day terms before the 2018
collapse) and was toughened in 2024-25 (construction retentions added; the export now
carries three policy regimes). The data has been used only for compliance monitoring
and policy evaluation; no academic paper tests its distress-signal content. Payables
stretching is a classic textbook precursor of failure (liquidity extracted from the
least-priced creditor class), the disclosure is mandatory and standardised, and the
outcome record (Gazette insolvencies: Carillion, ISG 2024, Buckingham Group 2023, and
every smaller reporter) is public and event-dated. The trade-credit literature
(Petersen-Rajan through Barrot, Breza-Liberman) treats terms as financing choices;
nobody has the panel of self-reported payment behaviour linked to the reporter's own
subsequent credit outcome.

## Research questions

- RQ1: Do deteriorations in reported payment behaviour (days-to-pay drift, late-share
  spikes, terms lengthening) predict the reporter's subsequent insolvency,
  administration, going-concern flags, or covenant-adjacent distress (late filing,
  auditor change), 6-36 months ahead, beyond iXBRL financials?
- RQ2: Is the signal asymmetric: informative in sectors where trade credit is the
  marginal financing (construction, facilities, retail supply chains) and inert
  elsewhere?
- RQ3: Do firms game the disclosure (bunching below late-payment attention thresholds,
  terms redefinition, non-filing before failure, with non-report itself as signal)?
  Compliance gaps are measurable against the CH population of in-scope firms.
- RQ4: What does reporter-side stretching imply for supplier-side exposure: an
  aggregate "trade-credit at risk" series by sector (the systemic framing, without
  needing buyer-supplier links).

## Lead datasets (all open, no registration)

- Payment practices reporting service (gov.uk "Check when large businesses pay their
  suppliers", check-payment-practices.service.gov.uk): full CSV export of every
  published report; duty applies to financial years from 6 April 2017, half-yearly,
  large companies/LLPs; regime amendments 2024-25 in the export as Regime-1/2/3.
  Downloaded 2026-07-20: 111,286 reports, 10,149 reporters, 98.9 MB. See
  data/raw/DATA-MANIFEST.md.
- The Gazette insolvency notices (thegazette.co.uk, anonymous Atom/JSON feeds) for
  outcomes: winding-up orders, administrator appointments, CVL resolutions and
  liquidator appointments. Programme pull on disk (2022-2024 bounded sample, 55,716
  notices, _shared-infrastructure); full-window extension is G1 work under the
  documented fair-use terms.
- Companies House iXBRL accounts (free bulk monthly products) for financial controls
  and the in-scope population (threshold tests computable from accounts); parser and
  two monthly products on disk (_shared-infrastructure). Register snapshot 2026-07-01
  (companies_basic.parquet) for status/dissolution joins.

## Nearest neighbours and the delta

1. Barrot (2016), Journal of Finance (payment terms and firm dynamics, French
   trucking) and Breza and Liberman (2017), Journal of Finance (trade-credit
   regulation): terms as financing/regulation. Delta: mandated self-disclosure of
   realised payment behaviour, linked to the reporter's own failure; UK census scope.
2. "The impact of late payments on SMEs' access to finance" (Economic Modelling,
   2024): victim-side consequences of late payment. Delta: perpetrator-side signal
   content; distress prediction, not financing effects.
3. Government PPR impact assessment / post-implementation review (2023-25):
   compliance and prompt-payment policy evaluation. Delta: no outcome linkage, no
   prediction, no gaming analysis.

Full G3 nearest-neighbour searches remain mandatory before any manuscript claims
novelty (programme protocol).

## Method sketch

Panel of reporter-half-years (actual: ~111k report-periods from ~10k reporters, an
order of magnitude above the proposal's estimate); within-firm event-time paths of
payment metrics into insolvency events (matched non-failing controls by sector-size);
survival models with payment-behaviour covariates against iXBRL baselines
(incremental AUC/PR on the minority class, class-conditional); bunching/manipulation
tests at salient round numbers and the 30/60-day policy focal points; non-filing
hazard. Outcomes come from the Gazette event record, not register presence, so the
survival design is label-safe under the Companies House dissolved-firm constraint;
the covariate panel (accounts of failed firms) persists in the archived CH monthly
accounts products, verified at Stage-0.

## Guardrails (programme rules, all inherited)

- Public data only; no registration walls crossed; Gazette fair-use terms respected
  (5 req/10 s cap, night-window bulk pulls, identifiable UA).
- Measurement-first: the paper's product is the measured signal content and the
  trade-credit-at-risk series; no structural causal claim about payment behaviour.
- Class-conditional evaluation on the rare event class (insolvency among large
  reporters); PR-AUC and per-class calibration alongside AUC; never headline
  accuracy on the majority class.
- MDE reported for every null (if payment behaviour carries no incremental signal,
  the null is publishable only with its minimum detectable effect stated).
- Dissolved-firm constraint: never build survival labels from register presence;
  Gazette events only. Covariate retrieval for dissolved firms via archived monthly
  accounts products (Stage-0 check S0-7).
- Every number from a deterministic, seeded Python pipeline (shared venv); RESULTS.md
  the single source of truth; independent QA audit before manuscript numbers.
- House style: 0 em dashes, British spelling, no bold/italic emphasis; .docx via the
  shared converter; verified references; three-referee red team before submission.

## Stage gates

- G0 scaffold: this file, workspace tree, data manifest. DONE 2026-07-20.
- G1 data-real: lead datasets downloaded and loading in pandas; Stage-0
  identification checks run on the real data (code/00_stage0.py, results/stage0.json,
  results/STAGE0.md). Full-window Gazette extension (2017-2026, night-window pull)
  and historic monthly accounts coverage plan costed if Stage-0 passes.
- G2 results-real: pipeline plus QA audit; the abstract-carrying statistic (the
  pre-failure days-to-pay drift, or the incremental minority-class lift) named and
  attacked first; matched-control design frozen before outcome regressions.
- G3 draft: references verified, nearest-neighbour delta restated against a fresh
  search; novelty gate passed in writing.
- G4 manuscript .docx via the shared converter, native OMML.
- G5 red-teamed (three referees) and revised; then commentary and programme report
  updates.

## Stage-0 identification checks (the gate this workspace opens on)

Named checks, run by code/00_stage0.py against the real downloaded data:

- S0-1 Existence and coverage: the full PPR export loads; report counts, distinct
  reporters, half-yearly cadence, coverage 2017-2026, regime split.
- S0-2 Signal fields: non-null coverage of average time to pay, the three payment
  bands, share paid outside agreed terms, standard-terms fields; bands sum sanity.
- S0-3 Join key: company-number well-formedness and match rate into the CH register
  snapshot (5.73m companies).
- S0-4 Outcome linkage: distinct PPR reporters with a subsequent Gazette insolvency
  event in the on-disk 2022-2024 window; event counts by type; minority-class rate.
- S0-5 Event-time path observability: pre-event report counts per failed reporter;
  months from last report to event; last-report average days-to-pay of failed
  reporters against the panel median (raw peek only, no modelling).
- S0-6 Non-filing signal: share of failed reporters silent for more than 12 months
  before the event (the RQ3 non-report margin is observable).
- S0-7 Dissolved-firm constraint (the binding check named in the proposal): PPR
  reports of dissolved/failed firms persist in the export; accounts of since-failed
  firms retrievable from archived CH monthly products (empirical intersection of the
  on-disk September-2023 accounts product with Gazette-event firms); named autopsies
  (Carillion, ISG, Buckingham Group) present in the PPR export.
- S0-8 Bunching feasibility: mass at round numbers (30/45/60/90/120) in standard
  payment periods and average days-to-pay, so RQ3's bunching test has a substrate.

Verdict rules: PASS if the design exists in the data (coverage, join, events, paths,
persistence all demonstrated); MARGINAL if any leg is thin (say which); BLOCKED if a
user-side unblock is required (name it); FAIL if the design does not exist (say why).
