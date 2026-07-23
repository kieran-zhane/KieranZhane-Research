# UK-34 Stage-0 gate — Five Supervisors, One Verdict?

**Date:** 2026-07-23. **Agent:** F5 Stage-0 gate. **Pipeline:** `code/00_stage0.py` run with the shared venv python; machine-readable output in `results/stage0.json`. Every number below was printed by that script from data on disk or live API calls. Reports on disk with provenance in `data/raw/MANIFEST.md`.

## VERDICT: FAIL

The five-supervisor comparative backtest, as specified, does not exist in the published record. Only 2 of 5 legs are scoreable; the gate requires at least 3. This is a publication-record fact, not a data-access problem: no user-side unblock changes it, and no leg substitution rescues it before 2031.

The scoreable count and the reasons:

| Leg | Finest published granularity | Scenario horizon end-dates | Scoreable? | Why / why not |
|---|---|---|---|---|
| BoE CBES (May 2022) | Sector-level, chart-only: Chart 4.4, 7 sectors x 3 scenarios, cumulative 30-year impairment change. No bank-level results. | Scenario window 2021-2050 | YES | Already scored by UK-8 (submission-ready) against the E&W insolvency register under a pre-registered convention lattice; imported, not recomputed |
| ECB 2022 CST (July 2022) | Sector-level, chart-only: Chart 14, 22 GHG-intensive sectors, cumulative loan losses in bp of REA, short-term disorderly vs baseline by 2024; aggregate of the 41 bottom-up banks. No bank-level results. | Short-term disorderly 2022-2024 (ELAPSED); physical one-year 2022; long-term 2030-2050 | YES | 22-sector projection with elapsed window; open realised registers exist at joinable granularity (below); requires chart digitisation with the UK-8 perturbation certificate |
| Fed pilot CSA (May 2024) | Asset-class participant averages (Figure 10: CRE and corporate PD, 2 scenarios); qualitative-heavy; no sector breakdown | Transition 2023-2032 (NOT elapsed); physical one-year 2023 = hypothetical hurricane (counterfactual event) | NO | Fails granularity AND horizon AND activation; pre-registered expectation in the scout file, confirmed on the PDF |
| BoC/OSFI pilot (Jan 2022) | Sector-level, chart-only (Charts 16-18: 9 sectors, PD change vs counterfactual baseline; segment detail in Chart 18); no bank-level results | 2020-2050; published time-axis nodes 2030, 2040, 2050 (Chart 17) | NO | Earliest published node is 2030: nothing has elapsed; outputs are relative to a counterfactual baseline, not levels; activation gate would also bind |
| APRA CVA (Nov 2022) | Sector-level (ANZSIC division, Figure 12) and regional (SA4, Figures 3-8) loss rates, chart-only; aggregate of the 5 banks | 2022-2050 (NGFS Phase II vintage); published quantitative changes measured from 2030 to 2050; scenario divergence 2031-2050 | NO | The publication convention (whole-horizon annualised rates, or changes from 2030) leaves no near-term object; the Delayed Transition scenario is baseline by construction before 2031 |

**Scoreable legs: 2 of 5 (CBES, ECB). Required: >= 3. Verdict: FAIL.**

Anchoring: every classification above is anchored to strings verified present in the PDFs by `00_stage0.py` (anchors 2/2, 4/4, 3/3, 3/3, 4/4 across the five reports; all 22 ECB Chart 14 sector labels and all 9 BoC Chart 16 sector labels found in the extracted text).

## Replacement-leg check (supplementary, decision-relevant)

The obvious substitute, the ACPR 2020 pilot (results June 2021, on disk), does NOT rescue a third leg: its published sector-level cost-of-risk and PD dynamics are measured over intervals anchored at 2025, 2035 and 2050, with the first projection interval ending 2035. Nothing near-term has elapsed. Anchors verified in the English-edition PDF.

## Named check 3: projections-vs-realisations feasibility, per leg, with exact join keys

### Leg 1 — CBES (scoreable, imported from UK-8)

| Item | Value (computed) |
|---|---|
| Projection object | Chart 4.4 digitised: 7 rows, 7 sectors, 3 scenarios (UK-8 `cbes_chart44_sectoral.csv`) |
| Realisation register | Insolvency Service record-level, on disk in UK-8: section x quarter panel, 902 rows, 41 quarters (2016Q1-2026Q1), 22 SIC sections |
| Join keys | CBES sector label -> SIC 2007 section set (UK-8 pre-registered mapping, 36-mapping perturbation grid already run) |
| Cells | n = 7; critical two-sided absolute Spearman rho at alpha 0.05 = 0.750 (exact permutation, computed) |
| Status | Scored; UK-8 verdict: not positively informative, not robust to trend or rate conventions |

### Leg 2 — ECB 2022 short-term disorderly (scoreable now)

| Item | Value (computed) |
|---|---|
| Projection object | Chart 14: cumulative loan losses by 2024, short-term disorderly vs baseline, bp of REA, 22 sectors (all 22 labels verified in the PDF text); digitisation with perturbation certificate required at G1; REA weights from Chart 6 |
| Realisation register A | EBA transparency exercise (on disk, UK-19): vintages TE2020_autumn-TE2025; TE2024 credit template carries 19 distinct nonzero NACE sector codes, periods 202309-202406; NPL/stage formation by counterparty NACE section, euro-area banks |
| Realisation register B | Eurostat sts_rb_q (live API call succeeded): BKRT bankruptcy declarations, EA20, quarters 2022-Q1 to 2026-Q2, 8 activity groupings plus total (B-E, F, G, H, I, J, K-N, P-S) |
| Join keys | ECB CST sector label -> NACE Rev 2 section (pre-registered in `00_stage0.py`: 22 sectors -> sections A, B, C, D, E, F, G, H, L) -> EBA NACE section; and -> Eurostat grouping (B-E, F, G, H, K-N) |
| Cells | 9 at EBA section level (meets the spec floor of 8-10, at its bottom edge); only 5 at Eurostat grouping level (A not covered by sts_rb_q; 20 of 22 ECB sectors map into covered groupings). Critical two-sided absolute Spearman rho at n = 9 is 0.667 (computed, 200k permutations, SEED 0) |
| Elapsed | Yes: window ends 2024-12; realisations available through 2026-Q2 (Eurostat) and 202406+ (EBA) |
| Caveats binding at G1 | The 22-to-9 aggregation needs REA weights (Chart 6 digitisation); the EBA register is a bank-population match to the CST but stage-3 formation is not loss rate; activation gate must be run on the scenario variables (carbon price path did not realise; energy-price channel partially did) |

### Leg 3 — Fed pilot CSA (not scoreable)

| Item | Value |
|---|---|
| Projection object | None at scoreable granularity: Figure 10 gives participant-average PD for CRE and corporate portfolios only, 10-year window 2023-32 (not elapsed); physical module is a hypothetical 2023 hurricane (counterfactual) |
| Would-be realisation register | FFIEC CDR public (HTTP 200 verified) call-report charge-off/delinquency aggregates by loan class |
| Would-be join keys | Asset class (CRE, C&I) x year; no sector key exists on the projection side |
| Earliest scoreable date | 2033-01, and only if a future publication adds numeric outputs; RQ2 registry entry |

### Leg 4 — BoC/OSFI pilot (not scoreable)

| Item | Value |
|---|---|
| Projection object | Charts 16-18: 9 sectors (all labels verified), PD percentage change vs counterfactual baseline; published nodes 2030/2040/2050 |
| Would-be realisation register | OSB insolvency statistics by NAICS (HTTP 200 verified) |
| Would-be join keys | Pilot sector -> NAICS division set (livestock/crops/forestry -> 11; coal/oil and gas -> 21; refined oil -> 324; electricity -> 2211; energy-intensive -> 31-33 subset; commercial transportation -> 48-49) |
| Earliest scoreable date | 2031 (2030 node), and only under an activation verdict, since no below-2C immediate policy path was realised in Canada 2020-2026; forward-register entry |

### Leg 5 — APRA CVA (not scoreable)

| Item | Value |
|---|---|
| Projection object | Figure 12 (ANZSIC-division annualised loss rates, Delayed Transition) and Figures 3-8 (SA4 mortgage loss rates); changes measured from 2030 to 2050 |
| Would-be realisation register | ASIC insolvency statistics by industry and APRA quarterly ADI statistics (both HTTP 200 verified) |
| Would-be join keys | ANZSIC division (projection) -> ANZSIC division (ASIC series 1A/1B); SA4 region -> no open bank-loss register exists at SA4: regional arm unjoinable on public data even in 2031 |
| Earliest scoreable date | 2031 at the earliest for the sector arm; the SA4 arm is blocked by realisation granularity permanently on current publications |

## Key computed numbers

- 5 exercise reports on disk: 78 + 57 + 46 + 62 + 43 pages, hashes in MANIFEST.md; anchor checks passed 16/16 across the five named legs.
- ECB Chart 14 sector labels found: 22/22; BoC Chart 16 labels: 9/9.
- Scoreable legs: 2/5 (needs >= 3).
- ECB leg comparable cells: 9 (EBA section level), 5 (Eurostat grouping level); CBES leg cells: 7.
- MDE floors: critical absolute Spearman rho = 0.750 at n 7 (exact), 0.667 at n 9 (permutation, SEED 0). Both scoreable legs sit in the large-effects-only regime.
- Eurostat sts_rb_q live slice: 756 values, EA20, 2022-Q1 to 2026-Q2, BKRT present.
- EBA transparency on disk: 6 vintages, TE2024 has 19 distinct NACE codes, periods 202309-202406.
- Reachability of would-be registers: 4/4 HTTP 200.

## Why FAIL and not MARGINAL or BLOCKED

- Not BLOCKED: every named input is open and on disk; there is no user-side unblock that creates a third leg. The blocker is the supervisors' publication choices (aggregate-only, counterfactual-relative, or post-2030 outputs), which no registration or purchase changes.
- Not MARGINAL: MARGINAL would mean three legs with one thin. There are two, and the two nearest candidates for a third fail on hard dates, not on effort: BoC/OSFI's earliest published node is 2030 (scoreable 2031), APRA's published changes start at 2030 (scoreable 2031), the Fed's transition window ends 2032, and the ACPR substitute's first interval ends 2035. No amount of build work moves a calendar.
- The scout file pre-committed this decision path: "If (a) fails the flagship is not viable in backtest form and collapses to the RQ2/RQ4 registry paper — that decision is taken at Stage-0, not after a pipeline exists." Condition (a) (ECB granularity) in fact PASSES; it is the leg count that fails. The same pre-commitment logic applies and the decision is taken here.

## What survives (for the coordinator, not started by this gate)

1. The two-leg object (CBES + ECB) is real and both legs sit at the small-n MDE floor. A two-jurisdiction backtest is UK-8 plus one new leg; whether that clears the delta bar over UK-8 is a portfolio decision, not a Stage-0 one.
2. The RQ2/RQ4 registry paper ("why the first generation cannot be backtested, and the publication standard that would fix it") is fully feasible on the documents on disk; its evidence base is exactly this gate's granularity/horizon census, extended and hardened. Ladder per spec: Climate Policy, not Nature Climate Change.
3. A forward register: BoC/OSFI 2030 node and APRA sector arm become scoreable in 2031; the Fed window closes 2032; ECB Fit-for-55 one-off later. The wave-3 spec already frames this as the versioned-artefact route.
4. If the coordinator ever considers leg substitution, ACPR is now checked and excluded on the same calendar grounds; no other first-generation exercise with an elapsed near-term numeric sectoral projection was identified at this gate.

## Guardrail compliance

Public data only; no accounts created; no walls encountered on any used route (the earlier wave-3 note that fema.gov blocked fetches did not bind here). Downloads total under 12 MB, far below the cap. All computation in the shared venv (`fitz`, `pandas`, `numpy`; `requests` is absent from the venv and stdlib `urllib` was used instead). SEED 0 where sampling was used. No git commands run.
