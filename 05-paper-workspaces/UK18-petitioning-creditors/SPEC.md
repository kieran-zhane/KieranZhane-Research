# UK-18 - Who Pulls the Trigger? Creditor Identity and the Enforcement Cycle in UK Corporate Insolvency

Candidate code CR-3 (NEXT-WAVE-CREDIT.md) - Pillar: credit risk - Sector: SME/corporate credit
Tier 1 - Identification risk: low-moderate - Status: G0 scaffold opened 2026-07-20 (this file)
Target ladder: Journal of Corporate Finance -> Journal of Banking and Finance -> Journal of Financial Stability

## The gap

Every winding-up petition against a UK company is advertised in The Gazette (notice code
2450) with the petitioning creditor named in the notice text, alongside dismissals (2461)
and subsequent winding-up orders (2452). This is a public census of who forces firms into
compulsory liquidation, and when. Nobody has built it. The composition is known
anecdotally to be dominated by HMRC and to swing violently with policy: CIGA 2020
suspended most petitions (June 2020, tapering to March 2022), then HMRC's post-COVID
enforcement resumption drove compulsory liquidations to multi-decade highs in 2023-25.
Measured corporate "default" is therefore partly a function of one creditor's enforcement
stance, a state-contingent label problem directly analogous to the CARES-forbearance
confound the programme documented on the SFLLD, now on the corporate side, and a direct
data-quality input to UK-10's BritCredit labels (Gazette-derived default labels inherit
the enforcement cycle). The nearest UK finance work (Franks and Sussman) studied bank-led
distress resolution from proprietary bank files twenty years ago; the public petition
record has never been exploited.

## Research questions

- RQ1: What is the composition of petitioning creditors (HMRC, banks and asset-based
  lenders, trade creditors, landlords, employees) 2010s-2026, and how did it shift across
  the CIGA windows and the HMRC resumption?
- RQ2: Do creditor types enforce on different margins: firm size, age, sector,
  balance-sheet state (iXBRL join), days since distress signal (late filing, striking-off
  notices)? Is HMRC a slow enforcer that lets zombies accumulate, or an indiscriminate
  one?
- RQ3: How much of the 2022-25 compulsory-liquidation wave is enforcement catch-up versus
  new distress? Construct an enforcement-adjusted insolvency series (the counterfactual
  insolvency rate under constant petitioner behaviour).
- RQ4: What do petition-to-order conversion rates (petitions dismissed or withdrawn
  versus granted, visible in Gazette notice sequences) reveal about petitioning as a
  collection device rather than a liquidation device, by creditor type?

## Lead datasets (all open, verified live 2026-07-20)

1. The Gazette insolvency notices, open Atom feed and per-notice structured XML
   (thegazette.co.uk/data; Open Government Licence v3.0, personal-data reuse excluded;
   anonymous access, fair-use rate limits observed). Notice types: 2450 petitions to wind
   up (companies), 2451 petitions to wind up (partnerships), 2452 winding-up orders, 2461
   dismissal of winding-up petition. Petitioner named in the per-notice full text
   ("presented on <date> by <petitioner> of <address>"). The feed's own content snippet
   truncates at about 200 characters, before the petitioner name: petitioner extraction
   therefore requires per-notice fetches, quantified at Stage-0 on a stratified sample.
   G1 gate named in the proposal: quantify parseable petitioner-name coverage by year
   before committing the start date. The programme's existing pull window opens 2022-01;
   the paper is viable on 2022-26 alone and strengthens with backfill.
2. Insolvency Service company insolvency statistics (gov.uk, open): monthly releases with
   long-run CSV series and, since the current release format, record-level data for
   England and Wales and Scotland. The independent aggregate cross-check for the Gazette
   census.
3. Companies House iXBRL accounts and register (already on disk in
   _shared-infrastructure: companies_basic.parquet, accounts May 2026, ch_register
   snapshot) for firm covariates. HMRC annual reports for enforcement-policy dating.

## Nearest neighbours and the delta

1. Franks and Sussman (2005), Review of Finance: UK distressed-SME resolution inside
   banks' rescue units, proprietary data, pre-2000. Delta: public census, all creditor
   types, 2020s enforcement cycle; the petition margin (pre-insolvency) not the workout
   margin.
2. Commercial trackers (for example CompanyDebt's monthly Gazette WUP tracker): proves
   the data parses; counts only, no creditor-type analysis, no research design. Delta:
   petitioner identity, firm covariates, policy windows.
3. CIGA 2020 post-implementation review and insolvency-law commentary: documents the
   moratorium; no quantitative composition or counterfactual work. Delta: the
   enforcement-adjusted insolvency series.

Full G3 nearest-neighbour searches remain mandatory before any manuscript claims novelty.

## Method sketch

Parse petitioner names from 2450 notices; classify by creditor type (HMRC exact match;
banks via the FCA register; remainder trade/landlord via Companies House match of
petitioner names; classification quality is itself a documented measurement contribution,
per UK-1a's template). Event studies around the dated CIGA thresholds and the HMRC
resumption; competing risks at firm level (petition by type versus CVL versus strike-off)
on the iXBRL-matched subsample; decomposition of the 2022-25 wave into enforcement
catch-up versus new distress. Petition-to-order conversion by creditor type from Gazette
notice sequences (2450 -> 2452 or 2461 on company number).

## Guardrails (programme rules, inherited)

- Public data only; anonymous open feeds; fair-use rate limits observed; no accounts, no
  walls. OGL v3.0 personal-data exclusion respected: petitioner analysis at creditor-type
  level, no personal-data reuse of named individuals.
- Measurement-first: the census and its coverage properties are the product; causal
  claims are confined to sharply dated policy windows and stated as event-time
  descriptions unless identification survives the G2 confound attack.
- Every number from a deterministic, seeded Python pipeline in the shared venv;
  RESULTS.md the single source of truth; independent QA audit before manuscript numbers.
- Class-conditional metrics throughout: petitions are rare events relative to the firm
  population, and petition-to-order conversion is evaluated class-conditionally by
  creditor type.
- MDE reported for every null (event-study nulls around CIGA thresholds especially).
- The abstract-carrying statistic (the enforcement-composition share of the 2022-25
  wave) gets the confound attack first: seasonality, court capacity and listing backlogs,
  bulk-petition days, and the dissolved-firm constraint on covariate joins.
- Companies House dissolved-firm constraint: no survival design from the current register
  alone; Gazette event records carry the labels (the programme's standing ruling).
- House style: 0 em dashes, British spelling, no bold or italic emphasis, verified
  references, .docx via the shared converter.

## Stage gates

- G0 scaffold: this file.
- G1 data-real: Stage-0 checks run on real downloads (see STAGE0.md); petitioner-name
  parse coverage by year quantified before the start date is committed; the census
  reconciles against Insolvency Service aggregates.
- G2 results-real: full pipeline plus QA audit; the abstract-carrying statistic named
  and attacked first.
- G3 draft: references verified, nearest-neighbour delta stated after fresh searches.
- G4 .docx via the shared converter.
- G5 three-referee red team plus revisions. Then commentary and programme report updated.

## Stage-0 identification checks (named at proposal, run in code/00_stage0.py)

1. Existence and coverage: feed totals for 2450 by year 2010-2026 (backfill depth), 2461
   and 2451 by year; the 2022-26 bulk census pulled and counted by month.
2. Petitioner-name parseability by year (the named G1 gate): stratified per-notice
   full-text sample, regex parse rate by year, 2022-2026 plus 2016 and 2019 backfill
   probes.
3. Creditor-type classifiability: HMRC share and other-type shares on parsed names.
4. Join keys: company-number extraction rate in per-notice full text (iXBRL join
   feasibility) and in feed snippets.
5. Petition-to-outcome sequencing: match rate from 2450 petitions to subsequent 2452
   orders (and 2461 dismissals) on company number, right-censoring respected.
6. Aggregate reconciliation: Gazette-derived monthly counts against the Insolvency
   Service compulsory-liquidation series (England and Wales), correlation and level
   ratio.
