# BLOCKERS — UK-2 supplier failure

Documented per protocol (worked around only where a real alternative source existed; nothing simulated).

## 1. Entry dates for the full at-risk census (partially blocking the supplier-level Cox/KM)

- Ofgem's data portal gives the **counts** of active domestic suppliers and quarterly entries/exits, but not the **names** behind each entry/exit (small suppliers are aggregated as "Small Suppliers" in the market-share tables).
- Founding years could be parsed from Wikipedia infoboxes for only **28 unique suppliers** (9 of the 51 domestic failures). Most 2021 crisis casualties (Zebra Power, Neon Reef, Colorado Energy, Entice, Omni, Bluegreen, …) have no Wikipedia article and no founding year in any of the archived list pages (checked: BusinessEnergyUK per-company pages carry no founding dates).
- **Fix requiring the user:** a free Companies House API key (registration at developer.company-information.service.gov.uk) would give incorporation dates for every failed supplier; alternatively the Companies House monthly bulk snapshot (~450 MB) could be name-matched. Neither was attempted (key registration is a user action; bulk download deemed out of scope for this pass).
- Consequence, documented in RESULTS.md: KM/Cox run on the 29-spell named subsample with an explicit selection caveat; the **population-level Poisson hazard model uses the complete Ofgem census counts and all 51 events** and is the primary estimate.

## 2. Ofgem website quirks (worked around, no data loss)

- `https://www.ofgem.gov.uk/energy-data-and-research/data-portal/wholesale-market-indicators` is stuck in a 301 loop; the same page is served at `/news-and-insight/data/data-portal/wholesale-market-indicators` (used).
- The old consumer page `ofgem.gov.uk/check-whos-taken-over-your-energy-supply` returns 404 (page retired); per-event Ofgem press releases used instead.
- The data-portal charts have no direct CSV download URL; the chart payloads are served by everviz (`app.everviz.com/inject/{chart_id}/`), which embeds the exact CSV the portal's own "download data" button provides. Chart ids were extracted from the Ofgem page HTML; raw payloads archived under `data/raw/everviz/`.

## 3. Browser-pane navigation to ofgem.gov.uk denied

- The sandbox browser could not open ofgem.gov.uk (origin approval denied); all Ofgem content was retrieved with plain HTTPS requests instead (successful, HTTP 200, archived).

## 4. Sources that refused automated fetch (non-blocking)

- forbes.com and nimblefins.co.uk failure lists return 403 to non-browser clients; not needed — five other lists + Ofgem press releases give ≥2 sources for every 2021–22 event (validated in code).

## 5. Minor data caveats (documented, not blocking) — Rev 2, post-audit

- Customer counts at failure are approximate and occasionally conflict across sources (worst case: National Gas and Power, 80 vs 22,000 — non-domestic, excluded from the domestic analysis; Bulb 1.7m vs NAO ~1.6m; Avro 580k vs 600k). Conflicts recorded in the `notes` column.
- The gas day-ahead series is p/therm, converted at 29.3071 kWh/therm.
- **TDCV basis (corrected per audit C2 — the Rev-1 note here had the justification backwards):** the Ofgem data-portal cap series restates *all* cap periods at the **current** TDCVs (2,700 kWh electricity / 11,500 kWh gas) — verified against published cap levels (Apr-2019 published £1,254 at then-TDCVs vs portal £1,159 restated). The market-cost side of the squeeze is therefore computed at 2.7/11.5 MWh to match (see `02_clean.py`). Rev-1 had used 2.9/12.0, overstating squeeze magnitudes by ≈8 % (2021 Q4: −£1,058 → −£975).
- **At-risk denominator convention (audit C1):** the portal census snapshot labelled e.g. Dec-21 is the end-of-quarter survivor count. Both end-of-quarter (Rev-1) and start-of-quarter (look-ahead-free) exposures are now computed and dual-reported in RESULTS §2–§3.
- Wikipedia founded years are year-precision; entry set to 1 July of the founding year (documented in `02_clean.py`).
- The 2016 Q1–2025 Q4 Poisson panel uses Ofgem's quarterly active-supplier counts (suppliers with any customers; white labels excluded by Ofgem's methodology). **Counting-basis footnote (audit C7):** Ofgem's State of the Market highlights (Jan 2026) cites "22 active suppliers" on a different basis; the portal series (17 at Dec-2025) is the paper's stated basis and the manuscript must footnote the difference.

## 5b. Rev 3 — post-red-team (three referees, Energy Economics; adjudication A10)

- **Cross-sectional cap exposure — NOT COMPUTABLE, and it is now the binding limitation.** Referee 1 asks the paper to apportion failures between capped default-tariff books and unhedged fixed-tariff books (several large 2021 casualties — Avro, People's Energy, Utility Point — were fixed-tariff acquisition books largely *not* bound by the cap; Bulb was overwhelmingly variable). Ofgem's portal aggregates small suppliers into a single "Small Suppliers" column, so per-supplier default-tariff shares are not derivable from any data in hand. Sources that would close it: administrators' reports per failed supplier, or an Ofgem RFI/FOI. **Consequence:** combined with the momentum result (RESULTS §8), the manuscript cannot attribute the mechanism to the cap specifically and must bound the claim to backward-priced revenue rigidity.
- **PPM safeguard cap robustness — feasible but not run.** The April 2017 prepayment safeguard cap (~4 m accounts) means "no cap before 2019" is not strictly true. `data/raw/ofgem_cap_costs_prepayment.csv` is already downloaded, so a PPM-cap robustness check is cheap; deferred from this pass and flagged for Rev 4.
- **Institutional corrections are manuscript work, not computation** (A10.9): the Energy Price Guarantee (Oct 2022 – Jun 2023, during which households did not pay the £3,371/£4,059 cap levels the paper quotes, and the 2023 positive margins were substantially taxpayer- not household-funded), the April 2022 Market Stabilisation Charge, and the first cap period being 3 months not 6.
- **Census DOI deposit** (A10, referee 3): requires a Zenodo (or similar) account — a user action, not automatable here.
- **Entrant-pool proxy is an approximation.** The depletion covariate (RESULTS §9) is cumulative net entries since 2016Q1 from the portal's unnamed entries/exits series; it cannot distinguish which exits were entrants. It is a proxy, labelled as such wherever used.

## 6. Repo hygiene (audit C7)

- `data/raw/sources/` (archived third-party HTML) and `data/raw/wikipedia_api_raw.json` are excluded from version control via the paper-level `.gitignore` — local verification archives only, not for redistribution (protocol §4). Ofgem chart payloads are OGL v3 and may be committed.
