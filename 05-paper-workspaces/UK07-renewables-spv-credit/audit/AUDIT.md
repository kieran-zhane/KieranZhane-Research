# QA Audit — UK-7 (Cannibalisation and Credit: Revenue Risk in the UK Renewables Fleet)

**Auditor:** independent QA agent (G2 gate review) · **Date:** 2026-07-15
**Audit target:** RESULTS.md + pipeline `code/01_download.py … 04_figures.py` + `data/raw/` + `figures/`
**Method:** full re-run of 02→03→04 from existing raw data; byte-level diff against committed outputs; checksum verification; line-by-line trace of every number in RESULTS.md; code review; 3 external ground-truth comparisons; licence check.

---

## VERDICT: **CONFIRM G2 — WITH CORRECTIONS**

The pipeline reproduces **byte-identically** from the committed raw data; every raw file matches its manifest sha256; every number in RESULTS.md traces to the regenerated outputs; three external ground-truth comparisons land on or within plausible distance of published figures. No critical or major errors were found. Five minor/trivial wording discrepancies (listed below) must be corrected in RESULTS.md and carried correctly into the manuscript; none changes any conclusion.

---

## 1. Reproduction from existing raw data — PASS (byte-identical)

Re-ran `.venv/bin/python code/02_clean.py`, `03_analysis.py`, `04_figures.py` on the committed `data/raw/` (01_download.py NOT re-run).

- All 7 `data/processed/analysis/*.csv` regenerated **identical** (diff clean): `auction_strikes_by_round.csv`, `capture_ratios.csv`, `negative_exposure.csv`, `negative_hours.csv`, `payment_flows.csv`, `realized_strike_vs_reference.csv`, `repd_operational_fleet.csv`.
- All 4 figures regenerated **byte-identical** (`cmp` clean): Figure_1 … Figure_4 PNGs.
- Every number in RESULTS.md was traced to the regenerated outputs: capture-ratio table (all 8 rows × 4 columns), baseline IMRP prices, negative-hours table (all 10 years, both series, min prices), exposure percentages (offshore 11.9/10.0, onshore 13.8/12.1, solar 9.9/6.2), payment-flow table (all yearly sums across the four tech groups match to the £m after rounding), 2022 payback decomposition (−173.20/−117.10/−52.07/−3.16), 25,910/110,639 negative-payment unit-days (recomputed: exact), awarded strikes for all rounds/technologies quoted, realized strike-vs-capture 2025 and 2022 gaps (all exact), REPD fleet numbers (exact), row counts and date spans in the Data table (all exact, incl. 328,494 raw / 164,118 aggregated MID rows and REPD 14,316 parsed vs 15,919 manifest lines).
- "Up to 69 distinct `Weighted_IMRP` values per day" — verified: max distinct values/day = 69 (82 units in settlement data), confirming the reference price is unit-specific as claimed.

## 2. Raw-data integrity — PASS

`shasum -a 256` over all 7 files in `data/raw/` matches `data/raw/MANIFEST.md` / `manifest.json` exactly (lccc_actual_cfd_generation, lccc_cfd_contract_portfolio_status, lccc_auction_outcomes, lccc_forecast_cfd_payments, lccc_imrp_actuals, repd_q1_2026, elexon_mid_2016_2026).

## 3. Code review for silent errors — PASS (no errors found; checks performed)

- **Units:** MWh→GWh (`/1e3`), £→£m (`/1e6`), capture price £/MWh (`rev / (gen_GWh*1e3)`) all correct; no MWh/GWh or £/£m slips found.
- **Generation weighting:** capture price = Σ(gen × unit-day Weighted_IMRP)/Σgen — matches the stated definition exactly; baseline is the simple time-average of the hourly IMRP series — matches. Strike weighting in (iv): capacity-weighted for awarded (auction), generation-weighted for realized — as stated.
- **Timezone/DST in negative-hour count:** raw IMRP is local-time hourly with genuine 23-row spring-forward days and 25-row (SP 1–25) fall-back days (checked 2024-10-27, 2025-10-26, 2025-03-30, 2026-03-29). The `drop_duplicates(["date","sp"])` in 02_clean drops zero rows (87,984 in = 87,984 out). Negative-hour counts are true hour counts. No DST loss.
- **Double counting:** zero duplicate (CfD_ID, Settlement_Date) unit-days; auction outcomes filtered to `Version == "Final"` (all 569 rows are Final — no Initial/Final double count).
- **Join-key duplication:** capture merge on `year` (unique) and exposure merge on `Settlement_Date` (day_neg unique per date) — no row multiplication.
- **Partial years:** 2016/2026 flagged in every output table and figure; no annualisation of partial years anywhere.
- **Zero/negative generation rows:** no negative-generation rows; 3,919 zero-gen rows carry ≈£0 payments in aggregate (1 row nonzero, immaterial) — inclusion in payment_flows is harmless.
- **Elexon MID:** volume-weighted across providers per SP as stated; zero-volume index publications excluded (defensible — no price signal — but see note N4).
- **Capture-ratio definition** in RESULTS.md §(i) matches the code and the CSV outputs verbatim.

## 4. External ground-truth comparisons (3 checks)

1. **AR6 auction results (DESNZ, Sept 2024).** Public record ([gov.uk AR6 results PDF](https://assets.publishing.service.gov.uk/media/66d6ad7c6eb664e57141db4b/Contracts_for_Difference_Allocation_Round_6_results.pdf); [ORE Catapult AR6 analysis](https://ore.catapult.org.uk/resource-hub/blog/allocation-round-6-results-and-analysis); [Regen AR6 brief](https://www.regen.co.uk/insights/cfd-ar6-analysis-offshore-energy)): fixed-bottom offshore cleared at £58.87/MWh with AR4-permitted-reduction re-bids at £54.23 (2012 prices), ~4.9 GW fixed; 400 MW floating at £139.93. Pipeline `auction_strikes_by_round.csv`: AR6 offshore min 54.23 / max 58.87 / capacity-weighted 57.39 over 4,941.58 MW; AR6 floating 400 MW at 139.93. **Exact match.**
2. **Annual CfD top-up totals.** Independent computation from the same LCCC dataset ([Turver, "Another Record Year for CfD Subsidies in 2025"](https://davidturver.substack.com/p/another-record-year-cfd-subsidies-2025)): 2022 net **−£346m** repaid; 2024 **£2.4bn**; 2025 record **£2.64bn**; **£12.2bn** cumulative since inception. Pipeline: −£345.5m; £2,360m; £2,640m; £12.17bn (2016–2025 sum of `payment_flows.csv`). **Match within rounding.**
3. **Negative-price hours.** [Modo Energy (Sept 2024)](https://modoenergy.com/research/sep-24-negative-price-explainer-marginal-generators-subsidized-nuclear-rego-ro-cfd-contracts-for-difference) and [NextEnergy Capital (Sept 2024)](https://www.nextenergysolarfund.com/wp-content/uploads/2024/09/NextEnergy-Capital-Insights-Negative-Power-Prices-GB-Wholesale-Energy-Market-Sept-2024.pdf) report **149** N2EX day-ahead negative hours in 2024 to end-Sept, **107** in 2023, **29** in 2022. Pipeline (LCCC IMRP, full years): **155** (2024), **98** (2023), **22** (2022). Same magnitude and trend; exact equality is not expected because the IMRP is the volume-weighted combination of GB day-ahead auctions, not N2EX alone. Full-year 2024 GB figures reported publicly span ~155–179 depending on the index used. **Plausible — pass.**

## 5. Discrepancies found

| # | Severity | Location | Discrepancy | Required correction |
|---|---|---|---|---|
| D1 | **MINOR — must fix** | RESULTS.md §(i) headline | "wind capture ratios fell … to **0.88–0.91** (2024–26) — a **9–12 %** … discount" contradicts the paper's own table: offshore 2024 = **0.92** (exact 0.9249, i.e. 7.5 % discount). Wind range 2024–26 is 0.88–0.92. | Change to "0.88–0.92" and "8–12 %" (or restrict the claim to 2025–26). |
| D2 | **MINOR — must fix** | RESULTS.md §(iii) last line | "In H1 2026 **AR4 solar** is already a net payer (**−£9.7 m**)". −£9.71m is the **whole solar fleet** (AR1 +0.53, AR4 **−9.80**, AR5 −0.22, AR6 −0.21). | Either "AR4 solar (−£9.8 m)" or "the solar CfD fleet (−£9.7 m net, driven by AR4's −£9.8 m)". |
| D3 | **MINOR — must fix** | RESULTS.md §(iv) AR3 finding | Enumeration incomplete: 15 Pre-Start + 4 Terminated = 19 of 22; the other **3 are "Pre-MDD"** (Remote Island Wind: Costa Head 16.3 MW, Druim Leathann 49.5 MW, Hesta Head 20.4 MW; expected starts 2028–2030). Also "chiefly offshore" understates: **all 15** Pre-Start contracts are Offshore Wind (5,454.0 MW — verified). | State "15 Pre-Start (all offshore, 5,454 MW), 4 terminated, 3 pre-milestone (Remote Island Wind)"; replace "chiefly" with "all". |
| D4 | TRIVIAL | RESULTS.md Data table | Contract register described as "AR1–AR7 + Investment Contracts"; the register also contains **1 "Bespoke"** contract (612 = 211+130+99+92+27+22+16+14+1). | Add "+ 1 bespoke" or "+ Investment/Bespoke". |
| D5 | TRIVIAL | RESULTS.md Data table | Forecast CfD Payments labelled "Q3 2026 determination"; the file contains **Q3 and Q4 2026** determinations (1,380 rows, settlement days 2026-07-01→2026-12-31). Dataset is unused in any result. | Relabel "Q3–Q4 2026 determinations". |

Verified-correct claims specifically re-checked (no action needed): 0 of 22 AR3 contracts Live ✓; no `Allocation Round 3` value anywhere in 110,639 settlement rows ✓; 25,910 negative-payment unit-days ✓; 2022 the only net-payback year ✓; "1.6–2.2×" intensity-ratio range over full years 2019–2025 ✓ (min 1.57, max 2.21, correctly rounded); fleet totals 1.5 TWh (2017) → 27.2 TWh (2025) ✓.

## 6. Notes / cautions for the manuscript stage (not errors)

- **N1 — AR3 interpretation (claim-safety, important).** "No AR3 generation appears in a decade of settlement data" is literally true of the *CfD settlement* data, but must not be framed as "AR3 projects failed to build/generate". Seagreen, Dogger Bank A/B and Sofia are physically operational or commissioning plants whose owners have **delayed CfD activation** (register expected start dates 2026-07 … 2028-03) — a merchant-revenue strategy, itself a good finding, but a different claim. Also note AR3 was awarded in 2019 with delivery years from 2023/24, so "a decade of settlement data" describes the dataset span, not a decade of AR3 absence. The 15 Pre-Start contracts are *scheduled to* activate, not "never activated" in a permanent sense.
- **N2 — Causal language.** Capture-ratio decline is descriptive; "materialising as the CfD fleet grew" (§i) and "the mechanical driver of cannibalisation" (§ii) edge toward causal claims. The intensity-ratio mechanism (wind generates 1.6–2.2× more on negative-price days) is a defensible mechanical statement; fleet-growth-causes-capture-decline needs literature support or explicit correlational framing (note the non-monotonic 2022 dip, 0.86, is a gas-crisis volatility artifact, not cannibalisation).
- **N3 — External validity of capture ratios.** Ratios are computed on the *CfD fleet only*. The "Fleet context" paragraph extends the risk to merchant/RO/FiT capacity — a reasonable but untested extrapolation; flag as an assumption. Also, REPD covers larger sites only (≥150 kW), so REPD "operational solar 10,918 MW" is *not* UK total solar capacity (DESNZ official statistics put total UK solar materially higher once sub-150 kW rooftop is included). Do not cite REPD totals as national capacity.
- **N4 — Small methodological footnotes worth adding:** (a) 2026 partial-year capture ratios use a baseline through 13 Jul but generation through 5 Jul; aligning windows moves the 2026 baseline 92.95→92.55 (£/MWh) and the ratios by <0.005 — immaterial but worth a footnote; (b) zero-volume MID publications are excluded before volume-weighting; (c) Figure-4 caption "strikes 2–3× recent market prices" — AR1 2025 is 1.90×, IC 2025 is 2.53×; "≈2–2.5×" is safer; (d) wind 2017–18 starting range "~1.00–1.02" reflects offshore; onshore's first (tiny, 43.5 GWh) year 2018 was 1.06.
- **N5 — IMRP vs N2EX.** Negative-hour counts from the IMRP will not equal published N2EX/EPEX counts (see §4.3). Keep the "CfD reference price" framing when comparing with press/analyst figures.

## 7. Licence check — PASS, with required attributions

- **LCCC Data Portal** (all 5 LCCC datasets): dataset pages state **UK Open Government Licence** (OGL v3 linked). Permits copying, publishing, adapting, commercial use. Manuscript **must carry**: "Contains public sector information licensed under the Open Government Licence v3.0." ([dataset page](https://dp.lowcarboncontracts.uk/dataset/actual-cfd-generation-and-avoided-ghg-emissions))
- **DESNZ REPD**: Crown copyright, published on gov.uk under **OGL v3** — same attribution statement covers it.
- **Elexon MID**: Elexon's BMRS data licence permits free re-use including commercial, **but requires the exact attribution**: "Contains BMRS data © Elexon Limited copyright and database right 2026" plus, where possible, a link to the licence; use must not imply Elexon endorsement. ([Elexon copyright/licence page](https://www.elexon.co.uk/bsc/data/balancing-mechanism-reporting-agent/copyright-licence-bmrs-data/)) The manifest's "free re-use with attribution" description is accurate; the manuscript **must include the Elexon attribution statement verbatim**.

---

## Summary of required corrections (gate condition)

G2 is confirmed subject to editing RESULTS.md items **D1, D2, D3** (D4, D5 optional tidy-ups) and carrying notes **N1–N5** and the two licence attribution statements into the manuscript. No pipeline code changes are required; no number regeneration is required.
