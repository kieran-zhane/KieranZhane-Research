# UK30 — Use of Proceeds or Change of Label? Tracing the Additionality of the UK's Sovereign Green Financing Programme

Candidate code SUS-5 · Pillar: sustainability / green finance · Sector: green finance, sovereign debt · Tier 2 to 3 · Status: SCAFFOLD to G1 (Stage-0 run 2026-07-21; verdict MARGINAL) · Added 2026-07-21.

Target ladder: Climate Policy to Journal of Cleaner Production to Ecological Economics. Journal of Banking and Finance only if a credible market-outcome channel is added, but the framing is deliberately non-pricing.

Explicitly NOT a greenium estimate. This respects the programme excluded list, which rules out greenium and carbon-intensity-spread cross-sections.

## The gap

The UK has raised more than 43 billion pounds since September 2021 through green gilts and NS&I Green Savings Bonds, with HM Treasury publishing annual Allocation Reports that tag proceeds to named expenditure lines. The sovereign green-bond literature is dominated by the greenium, a pricing question that is contested and near-saturated. The under-examined question is additionality: are green-gilt proceeds financing new environmental expenditure, or relabelling budget lines that would have existed anyway given the fungibility of public money. Lam and Wurgler (NBER w32960, "Green Bonds: New Label, Same Projects") ran this on US corporate and municipal issuers and found a small share genuinely novel; it has not been run on a sovereign programme with disclosure as granular as the DMO and HMT reports. This is a governance and additionality audit, not a spread study.

## Research questions

- RQ1: Do the specific expenditure lines named in the UK Allocation Reports show a discontinuous increase in real spend after green-gilt financing began, relative to comparable non-green budget lines and to their own pre-programme trajectory (a difference-in-differences on departmental spending)?
- RQ2: What share of allocated proceeds refinances pre-existing or ongoing programmes versus initiates new expenditure, applying the Lam and Wurgler "new label, same project" taxonomy to the sovereign case?
- RQ3: Does the reporting itself meet its own additionality and impact-reporting claims, a reproducibility audit of the impact metrics in the allocation and impact reports?

## Lead datasets (verified open, retrieved 2026-07-21)

- UK Government Green Financing Allocation Reports, HMT and DMO. Three annual reports on GOV.UK and dmo.gov.uk: 2022 (FY2021-22), 2023 allocation and impact report (FY2022-23), 2024 (FY2023-24). Each ships a machine-readable data workbook (XLSX): named expenditures, green category, department, amounts by financial year, and impact metrics. Open, Open Government Licence v3.0.
- HMT Country and Regional Analysis (CRA) database, the candidate public departmental-spending join target for RQ1. CRA 2024 covers outturn 2019-20 to 2023-24 at segment granularity; CRA 2023 covers 2018-19 to 2022-23. Open, OGL v3.0. (Full PESA is the alternative but shares CRA granularity.)
- UK Government Green Financing Framework 2021, context for eligible-expenditure categories. Open.

## Nearest neighbours and the delta

1. Lam and Wurgler, "Green Bonds: New Label, Same Projects" (NBER w32960) — the method, on US corporate and municipal issuers. Delta: UK30 is the first sovereign-programme application, exploiting the DMO and HMT line-item allocation disclosure.
2. BIS "Sovereigns and sustainable bonds" and IMF WP 2024/120 — descriptive and market-development pieces flagging the fungibility problem conceptually. Delta: UK30 tests it empirically against real spending data.
3. "The unbearable lightness of the sovereign greenium" (CEPR) — a pricing study. Delta: UK30 is explicitly an additionality and use-of-proceeds audit, not a greenium estimate.

The delta is the conjunction: a sovereign programme, unusually granular line-item disclosure, an additionality taxonomy plus a reporting-quality audit, not a pricing claim.

## Guardrails (programme rules, inherited)

- Public data only; direct open downloads; never register, log in, or bypass any wall. Every number from a deterministic Python pipeline in the shared venv; RESULTS.md the single source of truth; independent QA before manuscript numbers.
- Measurement-first altitude. Additionality is intrinsically hard to identify from fungible public money; the paper lands as a bounded assessment plus reporting-quality audit, not a point causal effect. This is the paper's own central finding, stated up front (the identification-honesty discipline).
- The abstract-carrying statistic (RQ1's DiD coefficient, or the RQ2 refinancing share if RQ1 is rescoped) must be stress-tested against the obvious confound before any construction defence: green lines are chosen precisely because they were already growing, so a raw post-launch rise is not additionality.
- MDE reporting for nulls. Where a line shows no additional spend, report the minimum detectable effect rather than asserting a zero.
- Class-conditional and line-conditional reporting on rare or heterogeneous units. The panel mixes very large legacy lines (rail, flood defence) with small new funds; category-conditional and department-conditional statistics, not a single pooled average.
- House style: 0 em dashes, British spelling, no bold or italic emphasis; verified references (verified.csv); three-referee red team plus revisions at G5.

## Stage-0 finding (G1, run 2026-07-21 — see STAGE0.md, results/stage0.json)

Verdict MARGINAL. The named-expenditure panel exists and is well structured: 52 named expenditures, 6 departments, 7 green categories, financial years 2020-21 to 2023-24, 36.8 billion pounds tagged and department-tagged. RQ2 (new-versus-refinance taxonomy) and RQ3 (impact-metric reproducibility audit) are fully feasible from the reports alone and already show strong signal: 94.7 percent of cumulative allocation sits on programmes that pre-date the scheme, and 21.7 percent of all proceeds were allocated to spending in 2020-21, a year before the programme launched. The RQ1 external difference-in-differences, as specified, does NOT cleanly exist: the machine-readable public spending series at scale (CRA and PESA) resolves to accounting segment and COFOG function, not named programme, so only about 4 of 52 named lines (8 percent) have a dedicated, separable segment with a pre-2021 history; the rest are buried inside broad segments and cannot be isolated from non-green spend. RQ1 must therefore be rescoped to a hand-curated subset or reframed as the reports' own internal pre-versus-post, and the paper repositions on the RQ2 and RQ3 measurement core that the candidate section already designates as its real contribution.

## Stage gates

- G0 scaffold (this file). Done.
- G1 data-real: lead datasets downloaded and loading in pandas; Stage-0 identification checks run against real data; STAGE0.md and stage0.json written. Done, verdict MARGINAL.
- G2 results-real: pipeline plus QA audit; RQ2 taxonomy and RQ3 reproducibility audit built first (they exist now); RQ1 rescoped to the traceable subset or the internal pre/post; the abstract-carrying statistic named and attacked first.
- G3 draft: references verified; nearest-neighbour delta rechecked (Lam and Wurgler sovereign gap still open).
- G4 .docx via the shared converter, native OMML.
- G5 red-teamed and revised. Then the critical commentary and programme report are updated.
