# UK-16. Arrears Without Possessions: How Forbearance Rewired the UK Mortgage Distress Pipeline, 1990-2026

Candidate code CR-1 (NEXT-WAVE-CREDIT.md) · Pillar: credit risk, mortgage
sector · Tier 1 · Identification risk: low-moderate · Status: G2 COMPLETE
(G0, G1 and G2 done; headline attacked and WEAKENED; see RESULTS.md) ·
Added 2026-07-20, G2 completed 2026-07-22.

Target ladder: Journal of Financial Stability, then JBF, then International
Journal of Forecasting (forecasting variant: possession-flow projection under
rate paths). Housing-focused fallback: Journal of Housing Economics.

## The gap

The 2021-24 UK rate shock (Bank Rate 0.1% to 5.25%) produced the sharpest
repayment-burden increase since 1990, yet possessions stayed at roughly a
quarter of their 1991 and 2009 levels while arrears balances climbed past
£20bn. The wedge between arrears and possessions is the institutional
fingerprint of two decades of accumulated forbearance machinery: the 2008
Pre-Action Protocol, MCOB forbearance rules, the COVID possession moratorium,
and the June 2023 Mortgage Charter. No academic paper measures this pipeline
(entry via arrears bands, progression via claims and orders, exit via
possessions and sales) across the three rate or recession episodes, or asks
what the compressed possession margin means for loss-given-default and lender
incentives. It is the UK counterpart of the US foreclosure-delay literature,
which has no UK analogue despite better public data. The programme's
CARES-Act lesson (forbearance creates measurement breaks that masquerade as
low risk) is precisely the phenomenon, made the object of study rather than a
nuisance.

Stage-0 has now measured the wedge directly. On a like-for-like MLAR basis
(lender possessions over MLAR arrears cases) the compression is 3.11x for
2024; using MoJ court repossessions over the same denominator it is 4.50x
(a scope-inconsistent convention, since retired).
Across every defensible numerator, denominator and comparison year the factor
ranges 2.53x to 5.51x, and it is falling as rates normalise (3.79x, 3.11x and
2.53x for 2023, 2024 and 2025 on the like-for-like basis). The wedge is
robust; the single number is not, so the paper quotes the range with its scope
and date attached.

## Research questions

- RQ1: How does the arrears to claim to order to possession transition funnel
  differ across 1990-92, 2008-10 and 2022-25, at matched arrears severity?
  Where in the funnel did each era's forbearance layer bind?
- RQ2: Did the Mortgage Charter (June 2023) measurably divert flows (claims
  deferred, term extensions, interest-only switches), and did the diverted
  stock re-emerge as later-stage arrears in 2024-26 MLAR bands?
- RQ3: What is the geography of the residual possession margin: do
  court-level claim rates load on the leverage of local housing markets
  (Census 2021 mortgaged-tenure share times price-to-income) or on court
  capacity and backlog?
- RQ4: What does a compressed possession margin imply for LGD and
  provisioning: does slower resolution trade lower possession counts for
  higher severity (bridge to the programme's LGD machinery)?

## Lead datasets (all open, verified live 2026-07-20; see DATA-MANIFEST.md)

- MoJ Mortgage and Landlord Possession Statistics: quarterly, England and
  Wales; court-level CSV 1999-2026Q1 (218 courts), LA-level CSV 2003-2026Q1
  (363 codes); full funnel actions (claims, outright orders, suspended
  orders, warrants, repossessions), mortgage separable.
- FCA/BoE MLAR long-run tables: quarterly 2007Q1-2026Q1; arrears by severity
  band (five bands plus in-possession), forbearance shares (temporary
  concession, formal arrangement), new possessions, possession sales,
  possession stocks, capitalisations.
- MHCLG live tables 1300/1301 (CML and MoJ sourced): annual arrears bands and
  possessions 1969-2013, claims and orders 1990-2013; carries episode 1.
- Census 2021 TS054 tenure (all geographies incl. LSOA and LTLA); Land
  Registry Price Paid; BoE Bankstats effective rates; HMCTS civil justice
  backlog statistics (covariate layer, G1).
- UK Finance national arrears and possessions press data as cross-check only
  (the postcode series stays excluded per programme ruling).

## Nearest neighbours and the delta

1. Aron and Muellbauer (2016), Journal of Urban Economics 94, 32-53:
   aggregate UK arrears and possessions model, quarterly 1983-2014,
   double-trigger framework. Delta: their sample ends before the rate shock;
   national aggregates only; no court-level geography; no
   forbearance-institution decomposition; no funnel or pipeline framing.
2. BoE Financial Stability Report analyses of mortgagor stress (2023-25) and
   FCA Mortgage Charter monitoring: policy monitoring, not research; no
   episode comparison, no severity-matched funnel.
3. US foreclosure-delay literature (judicial vs non-judicial timelines and
   loss severity): the mechanism template; no UK counterpart exists on
   public data.

Full G3 nearest-neighbour searches remain mandatory before the manuscript
claims novelty.

## Method sketch

Build the quarterly funnel matrix (arrears band by stage) 1990-2026 by
splicing MLAR (2007 onward) with the historical CML and court series (1969
and 1990 onward, annual); severity-matched episode comparison (given X
severity of arrears, P(claim), P(order given claim), P(possession given
order) per era); interrupted time-series around sharply dated institutions
(Pre-Action Protocol November 2008, moratorium March 2020, Charter June 2023)
with the claims-to-arrears ratio as outcome; court-level panel regressions of
claim rates on Census leverage exposure and HMCTS backlog; MDE reported for
every null. Measurement-first: the paper's product is the funnel itself, with
the Charter ITS as the policy layer, not a structural causal claim.

## Guardrails (programme rules, all inherited)

- Public data only; direct open downloads; no registration, no scraping
  behind walls. The SN04769 quarterly backfill is a documented user-side
  browser step, not a dependency.
- Measurement-first framing; the funnel is the product; causal language
  reserved for the ITS layer with dated institutions and stated windows.
- MDE reported for every null (Charter diversion especially: state the
  smallest diversion the quarterly series could detect).
- Class-conditional discipline transposed to rare events: possessions are the
  thin tail of the funnel (13,598 court repossessions in 2022-25 vs 91,861 in
  2008-10); all rate comparisons carried with counts visible, never rates
  alone; small-count inference (exact or bootstrap) at court level.
- Splice honesty: CML months-in-arrears bands vs MLAR percent-of-balance
  bands need an explicit severity crosswalk; the crosswalk is reported with
  sensitivity bounds, and era comparisons are never quoted without it.
- Vintage discipline: MoJ CSVs are a 2026Q1 vintage snapshot; revisions
  tracked if later vintages are pulled; every number from a deterministic,
  seeded Python pipeline; RESULTS.md the single source of truth.
- House style: 0 em dashes, British spelling, no bold or italic emphasis,
  .docx via the shared converter, verified references, three-referee red
  team before submission.

## Stage gates

- G0 scaffold: this file, workspace tree. DONE 2026-07-20.
- G1 data-real: DONE 2026-07-22. The LA-code crosswalk is mechanised in
  code/geo.py and verified in code/01_crosswalk.py, closing the join to 100%
  over the whole 2003-2026 window as well as on 2024+. Covariate layer pulled
  and joined on the same 318 authorities: BoE rates, Land Registry HPI and
  Price Paid, ASHE pay, IMD 2019, and MoJ/HMCTS court timeliness. Two data
  faults found and recorded: the shared Price Paid copy in 02-datasets is
  truncated to 23.9% of the file, and the MoJ ODS timeliness sheet has a
  duplicated header that blanks the warrant-to-possession column in 62 of 85
  quarters unless deduplicated. SN04769 user-side backfill still optional and
  still the only route to quarterly episode 1.
- G2 results-real: DONE 2026-07-22, see RESULTS.md. Headline named as the
  scope-consistent MLAR-over-MLAR compression factor (3.79x 2023, 3.11x 2024,
  2.53x 2025), then attacked on stock-versus-flow matching and on regulated
  versus non-regulated composition. Outcome WEAKENED: the fully attacked 2025
  factor is 1.40x, least favourable cut 1.30x, and 64% to 72% of the log
  compression factor is duration and segment mix rather than possession
  propensity. The wedge reverses inside the non-regulated book. A third
  pre-registered attack on severity composition fails to overturn. The
  months-to-balance crosswalk and the normalisation-versus-composition
  question are settled in RESULTS.md findings 7 and 4.
- G3 draft: full nearest-neighbour search rerun; references verified.
- G4 manuscript .docx via the shared converter.
- G5 three-referee red team, revisions, submission pack.

## Stage-0 verdict

PASS (first run 2026-07-20; re-run and audited by the O4.8 gate 2026-07-22).
All eleven pass-fail checks hold on real downloaded data; see STAGE0.md and
results/stage0.json. Key numbers: full five-stage funnel at 218 courts
1999-2026 (13,598 mortgage repossessions in 2022-25 against 91,861 in
2008-10); MLAR severity bands and forbearance shares for 77 quarters,
2007Q1-2026Q1; episode-1 open annual series 1969-2013 (possessions 75,500 in
1991); LA join 98.1% on 2024+ codes, closing to 100% with the named boundary
crosswalk; compression factor 2.53x to 5.51x depending on scope and year,
3.11x on the like-for-like MLAR basis for 2024; ITS windows 39/69, 84/24 and
97/11 quarters around the three institutional dates.

Two marginal flags carried forward, neither verdict-changing. The compression
factor is a shrinking range rather than a point, so it is always quoted with
scope and date. RQ2 is the weak arm: on 11 post-Charter quarters the ITS can
only detect a level shift of 22.5% of the pre-Charter claims-to-arrears mean
or larger, so any RQ2 null must be reported with that MDE beside it.

The gate also fixed a silent parsing fault (a footnote marker glued to the
MLAR 2015Q1 regulated arrears-stock value was being read as zero, understating
that quarter by 62%) and wrote the missing data/raw/MANIFEST.md.
