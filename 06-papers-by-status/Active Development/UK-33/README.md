# UK-33: European supplier-failure census

Full title: One Crisis, Many Regimes: the European supplier-failure census, with the backward-priced-rigidity mechanism out of sample
Axis: Energy
Countries: GB, NL, CZ, ES, DE, FR (the merged mechanism arm adds Texas and Australia as regime-level observations)
Target journal: Energy Economics (ladder: then Energy Policy, then Utilities Policy; Nature Energy is the stated ambition if the census and gradient are stark)
Status: Stage-0 running as of 2026-07-23

UK-33 takes UK-2's corrected GB finding, that backward-priced revenue rigidity rather than the price cap specifically killed unhedged retailers during the 2021 to 2022 gas shock, and tests it out of sample across six European jurisdictions. It builds a harmonised registry of supplier failures, exits and licence revocations from Ofgem (owned), the Dutch ACM, the Czech ERU, Spanish BOE resolutions and German BNetzA and insolvency records, then asks whether failure incidence tracks each regime's cost-to-revenue repricing lag. This absorbs the scout's separately proposed four-market mechanism paper (backward pricing tested in Great Britain, Texas, Australia and the Netherlands), which supplies a Texas retailer-level hazard model and the Griddy inverse-placebo case as a second, deeper arm. The pre-specified attack fixes the abstract statistic, the cross-regime incidence gradient, against three named threats before construction: event-definition harmonisation (a narrow insolvency and supplier-of-last-resort definition against a broad any-involuntary-exit definition, both required to agree), denominator choice (per-supplier and per-customer incidence reported side by side, since supplier counts differ by two orders of magnitude across countries), and fiscal-intervention confounding (the gradient reported conditional on price-freeze and subsidy intensity coded from the Bruegel dataset). With around ten to fifteen jurisdictions the design stays at ordering and incidence level with exact permutation inference, never regression-causal claims.

Workspace: [`05-paper-workspaces/UK33-eu-supplier-failures/`](../../../05-paper-workspaces/UK33-eu-supplier-failures/).
