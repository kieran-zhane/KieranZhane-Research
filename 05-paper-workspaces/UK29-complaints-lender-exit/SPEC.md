# UK-29. Complained Out of Existence: Ombudsman Data, Redress Shocks and Lender Exit in UK Consumer Credit

Candidate code CR-7 (NEXT-WAVE-CREDIT.md) · Pillar: credit risk, consumer
credit and conduct-credit interaction · Tier 2-3 · Identification risk:
moderate-high · Status: STAGE-0 PASSED (G0 complete, G1 started) · Added
2026-07-21.

Target ladder: Journal of Banking and Finance, then International Review of
Financial Analysis, then Journal of Financial Stability.

## The gap

The UK ran a decade-long natural experiment the literature has not processed:
an entire consumer-credit segment (payday and high-cost short-term credit, then
home-collected and guarantor credit) was extinguished primarily through
complaint-driven redress rather than credit losses or funding, and the
complaint pressure is publicly measured. Wonga failed in 2018, CashEuroNet
(QuickQuid) in 2019, the Money Shop and Payday UK operator (Instant Cash Loans)
in 2019, Sunny (Elevate) in 2020, Provident closed home credit in 2021, Amigo
and Morses Club wound down in 2023. The Financial Ombudsman Service publishes
half-yearly firm-level complaint volumes and uphold rates; the FCA separately
publishes firm-level complaints data. The CFPB-based US literature shows
complaints data carries real information, but no one has used the UK records,
which are better for this question: the ombudsman uphold rate is a
quality-adjusted signal, and the redress channel (complaint, ombudsman award,
provision, equity depletion, exit) is a distinct, measurable failure mechanism
with live policy salience (the motor-finance discretionary-commission redress
of 2024-26 is the same machine running at billion-pound scale; the Consumer
Duty of July 2023 shifts the complaint-generation regime).

Stage-0 has now confirmed the object is in the data. Across 13 named failed or
wound-down lenders, all 13 are observable in the conduct series and 12 in both
FOS and FCA, each with a pre-exit complaint surge and post-exit disappearance:
Instant Cash Loans peaks at 180,239 complaints received on its 2019-20 annual
return, Provident Personal Credit at 41,060 in 2020 H2, Amigo at 35,095 in
2021 H1, before each leaves the register.

## Research questions

- RQ1: Do firm-level complaint surges and uphold-rate deteriorations predict
  lender exit or insolvency in consumer credit, ahead of accounts-based
  signals? Exits are the minority class, so evaluation is class-conditional.
- RQ2: Was the high-cost credit die-off loss-driven or redress-driven?
  Decompose failing lenders' balance-sheet deterioration from filed accounts
  (impairments versus redress provisions), the autopsy the sector never had.
- RQ3: Did the Consumer Duty (July 2023) shift complaint volumes, uphold rates
  or their information content (structural break), and what does the
  motor-finance episode look like in real time through the same lens?
- RQ4: Is there a credit-supply externality: did complaint-driven exit
  measurably contract high-cost credit access (Bank of England consumer-credit
  aggregates; government illegal-lending indicators), the welfare margin
  regulators debate?

## Lead datasets (all open, verified live and downloaded 2026-07-21; see DATA-MANIFEST.md)

- FCA firm-specific complaints data: half-yearly, firm-level, 27 workbooks
  2012 H2 to 2025 H2. A dedicated Consumer Credit sheet from 2016 H1 gives firm
  name, group, complaints received and closed, and percentage upheld: 2,668
  firm-period rows over 20 periods, 315 distinct firms. Firm-reported uphold
  rate. Publication threshold 500 complaints on the main return. The unit is a
  firm reporting period, not a clean calendar half-year: 3.6% of rows cover
  twelve months and only 37.7% of parsable windows share the modal start month,
  so volumes need an exposure adjustment (Stage-0 check C7).
- FOS business-specific complaints data: half-yearly, named business, 32
  workbooks 2009 H1 to 2025 H1. New-cases and Resolved sheets give total new
  cases, a product-group split including Banking and Credit, and the ombudsman
  percentage upheld: 7,320 business-half-year rows, 697 distinct businesses.
  Ombudsman uphold rate (the quality-adjusted redress signal). Threshold 30 new
  and 30 resolved complaints.
- Companies House accounts for failed lenders (redress provisions in the notes;
  administrators' reports on the failures) and the FCA Financial Services
  Register (permissions and exit dating): free APIs behind a user-side key
  registration, a G1 covariate and exit-dating layer. Stage-0 check C8 retired
  the earlier assumption that exit is simply readable inside the panel as the
  last-observed reporting period: 32.4% of firms disappear and later reappear,
  so that proxy is contaminated by publication-threshold churn and the Register
  is needed to clean the labels for the panel-wide hazard arm. The 13 named
  exits are externally dated and are unaffected.
- Bank of England Bankstats consumer-credit aggregates (open) for the RQ4
  credit-supply denominator.

## Nearest neighbours and the delta

1. Begley and Purnanandam (2021), Journal of Financial Economics, Color and
   Credit: CFPB complaints as a service-quality measure across areas. Delta: a
   firm-level UK panel with ombudsman uphold rates; the outcome is lender
   failure, not area-level quality.
2. Learning from Peers: Evidence from Disclosure of Consumer Complaints
   (Journal of Accounting and Economics, 2023): CFPB disclosure effects on
   firms. Delta: UK institutions; the redress (cash) channel, not the
   reputation channel; the exit margin.
3. FCA and academic work on payday regulation (price-cap evaluations, the
   high-cost credit review): regulation-side. Delta: the complaint-redress death
   mechanism itself, which is undocumented in research.

Full G3 nearest-neighbour searches remain mandatory before the manuscript
claims novelty.

## Method sketch

Firm-half-year panel 2013-2026 joining FOS and FCA complaints to Companies
House accounts and exit events. Hazard models with complaint covariates
(volume, uphold-rate level and change, product mix) against accounts-only
baselines, evaluated class-conditionally on exits (the minority class).
Case-study decomposition of the roughly ten major exits (redress provisions
versus impairments from filed accounts and administrators' reports). Consumer
Duty structural-break analysis. Motor-finance out-of-sample monitoring exercise
(the live-relevance hook). Identification honesty: complaints are endogenous to
firm scale and product mix, so the claim is predictive content and mechanism
decomposition, not a causal treatment of complaints.

## Guardrails (programme rules, all inherited)

- Public data only; direct open downloads; no registration, no scraping behind
  walls. The FCA Register and Companies House APIs are free-but-registered
  covariate layers, documented as user-side steps, not Stage-0 dependencies.
- Measurement-first framing; the predictive panel and the mechanism
  decomposition are the products; causal language is reserved for the dated
  Consumer Duty structural break with a stated window.
- Class-conditional evaluation on the rare event: exits are a small minority of
  firm-half-years, so performance is reported on exits (recall, precision-recall
  on the positive class), never on marginal accuracy that rare events flatter.
- MDE reported for every null (the Consumer Duty information-content shift
  especially: state the smallest change the panel could detect).
- Join honesty: no FRN is published in the complaints data, so the FOS to FCA
  link is a name join (measured at 58% exact-normalised in 2019 H1, and across
  all 18 overlapping periods running 55% to 84% with a median of 61%) and the
  register and accounts links are name to FRN or company number; the match
  procedure and its residual are a documented measurement contribution.
- Threshold honesty: the FOS 30 and FCA 500 publication thresholds left-censor
  small firms; the sample is the named, larger-complaint universe, and the scope
  is stated as such.
- Vintage discipline: the uphold column changes layout across FCA vintages
  (2021 H2 to 2022 H2 report counts); harmonised in the pipeline with a
  documented crosswalk. Every number from a deterministic, seeded Python
  pipeline; RESULTS.md the single source of truth.
- House style: 0 em dashes, British spelling, no bold or italic emphasis, .docx
  via the shared converter, verified references, three-referee red team before
  submission.

## Stage gates

- G0 scaffold: this file, workspace tree. DONE 2026-07-21.
- G1 data-real: lead datasets on disk, loadable, manifest written; join and
  threshold caveats measured. DONE for the two conduct panels (this run).
  REMAINING: FOS H2 2024 backfill (user-side or later republication); the FCA
  Register and Companies House covariate and exit-dating layer (user-side API
  keys); Bank of England Bankstats consumer-credit aggregates; vintage uphold
  harmonisation crosswalk; and, added by the 2026-07-22 Stage-0 re-run, an
  exposure normalisation for the 3.6% of rows on twelve-month windows and the
  staggered start months (C7), plus Register-based label cleaning to separate
  genuine exit from publication-threshold dropout before the panel-wide hazard
  arm is fitted (C8).
- G2 results-real: pipeline plus QA audit; the abstract-carrying statistic (the
  incremental predictive content of complaint covariates over an accounts-only
  baseline for exit, on the minority class) named and attacked first:
  endogeneity to firm scale, the naming threshold selection, the name-join
  residual, and reverse causation (exit driving late complaints).
- G3 draft: full nearest-neighbour search rerun; references verified.
- G4 manuscript .docx via the shared converter.
- G5 three-referee red team, revisions, submission pack.

## Stage-0 verdict

PASS (re-run and re-derived from source 2026-07-22, superseding the 2026-07-21
pass). Eight named identification checks resolved on real downloaded data; see
results/STAGE0.md and results/stage0.json, both now generated by
code/00_stage0.py and byte-identical across repeat runs. Key numbers: FCA
consumer-credit firm-period panel 2,668 rows over 20 periods (2016 H1 to
2025 H2), 315 firms, uphold rate present; FOS business panel 7,320 rows over 32
periods (2009 H1 to 2025 H1), 697 businesses, ombudsman uphold rate; the
consumer-credit segment isolable in both (459,455 FCA complaints, 153 firms in
2019 H1); the FOS to FCA name join at 58% in 2019 H1 and a 55% to 84% range
across all overlapping periods; 165 panel-wide disappearance events on 2,972
at-risk firm-periods, a 5.55% positive class rate, giving a minimum detectable
hazard ratio of 1.24 for a standardised covariate; and, decisively, 13 of 13
named failed lenders observable (12 in both sources) with pre-exit complaint
peaks up to 180,239 and post-exit disappearance. Consumer Duty and
motor-finance regime windows both present (15 and 5 FCA periods either side of
July 2023; single-firm complaint counts to 600,919 in 2025 H2).

Three corrections against the 2026-07-21 pass, all recorded in STAGE0.md. The
earlier loader matched the Consumer Credit sheet by table number, which moves
across vintages, and so silently dropped both 2016 halves; the panel is 20
periods and 2,668 rows, not 18 and 2,575. The 180,239 Instant Cash Loans peak
sits on a twelve-month return, not a half-year, so it is not comparable to
half-yearly peaks without adjustment. The 58% join rate was one period rather
than the range. Two checks were added that the design needs and did not have:
C7 exposure homogeneity and C8 panel-wide events with class balance and MDE.
