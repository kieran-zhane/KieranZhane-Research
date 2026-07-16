# Referee Report — Energy Economics

**Manuscript:** "When the Wind Pays Back: Cannibalisation, Negative Prices, and Credit Risk in Great Britain's Renewables Fleet"
**Referee 2** (applied econometrics / empirical methods)
**Date:** 16 July 2026

---

## 1. Summary of the paper and overall assessment

The paper computes, from the LCCC's open contract-level settlement record (110,639 unit-days, 2016–2026), (i) capture ratios for the CfD intermittent fleet, (ii) negative-price hour counts and the fleet's generation exposure to negative-price days, (iii) the scheme's two-sided payment flows, and (iv) realized strike-versus-capture gaps by allocation round, including the non-activation of the entire AR3 vintage; it then translates these into a project-credit framework.

I approached this as a reproduction exercise. I traced every number I spot-checked in the text and in Tables 2, 3, 4 and A1–A5 to the seven CSVs in `data/processed/analysis/`, read all four pipeline scripts line by line against the §5 definitions, independently recomputed several headline statistics from the processed parquet files (not from the paper's own summary CSVs), and inspected the four figures against their source tables. The verification record is unusually good: **every number I checked reproduced exactly** (details in §2), the §5 definitions match what `03_analysis.py` actually computes, and the included independent audit (`audit/AUDIT.md`) is genuine — its corrections (D1–D3) have been carried into the manuscript correctly, which I confirmed.

That said, I found one substantive analytical problem (a price-base artefact presented as an economic finding), one headline claim resting on unacknowledged tiny samples, and one repeated quantitative claim in the text that is contradicted by the paper's own CSV. All are fixable without new data, but two of them touch the abstract/highlights, so I recommend **major revision**.

---

## 2. Verification performed (what checked out)

So that the editor can weigh the criticisms below, I list what I verified and found correct.

**Numbers against CSVs (all match):**
- Table 2 (all 30 technology-year capture ratios and all 10 baselines) against `capture_ratios.csv` — exact after rounding, including the quoted unrounded values 0.9249 (offshore 2024), 0.914/0.903, 0.884/0.889/0.887, and the fleet-growth figures 1,485 GWh (2017 offshore), 25,363/1,522/291 GWh (2025), "eighteen-fold" (27,177/1,503 = 18.1).
- Table 3 (all 10 years × both series × minima) against `negative_hours.csv` — exact, including 168 h in 2025 = 1.92 % of 8,760 h, and −£99.01/MWh (2025 MID minimum).
- Table 4: I re-summed the four technology rows of `payment_flows.csv` for every year 2017–2026; all ten market-revenue, top-up, net and share figures match after rounding (e.g., 2022: 3,487.6 / −345.5 / 3,142.1 / −11.0 %). The cumulative 2016–2025 net top-up is £12,171 m — the text's "£12.2 bn" is correct. The 2022 payback decomposition (−173.2/−117.1/−52.1/−3.2) and the H1-2026 solar figures (fleet −9.71 m; AR4 −9.80 m) match; the manuscript states these correctly per audit correction D2.
- Table A2 (all 11 rows) against `realized_strike_vs_reference.csv` — exact, including the AR2 path quoted in §6.4 (−62.06, −79.81, +12.65, +18.86, +11.68, +4.78) and IC 2022 (+1.08).
- Table A1 against `auction_strikes_by_round.csv` — all capacity-weighted strikes and MW match (AR1 117.77/1,162 … AR7 90.91/8,245); AR3 min/max 39.65/41.611 as quoted in §3; AR5's technology composition as claimed.
- Table A3 (all 14 share/intensity cells) against `negative_exposure.csv` — exact; the stated extrema (min 1.57, max 2.21) are correct as computed.
- Table A5 against `repd_operational_fleet.csv` — exact; §7.2's "~30.4 GW wind, 10.9 GW solar" is the correct sum.
- Internal consistency: AR3 awarded offshore 5,466 MW (auction CSV) minus the terminated 12 MW Forthwind = 5,454 MW Pre-Start — the register-side and auction-side numbers agree; 234.6 − 12 − 189 = 33.6 MW matches the AR3 ACT capacity; 612 = 27+16+22+99+92+130+211+14+1 (Note A6c).

**Independent recomputation from parquet (bypassing the analysis CSVs):** offshore 2024 capture ratio 0.9249 on baseline £72.5179; 2025 negative hours = 168; AR4 2025 strike £65.68 vs capture £68.63, gap −£2.95. All reproduce.

**Definitions in §5 vs code (all match):** the capture price is Σ(g·p̄)/Σg over IMRP unit-days with positive generation and the baseline is the simple time-average of the hourly IMRP (`capture_prices()`, lines 45–63 of `03_analysis.py`) — exactly as §5 states; negative hours are counted directly on the hourly series; the intensity ratio is fleet-day sums, negative days vs other days; payment flows use `Weighted_IMRP` for IMRP rows and `Market_Reference_Price` for BMRP rows; awarded strikes are capacity-weighted over `Version == "Final"` rows; realized comparisons are generation-weighted indexed nominal strikes from settlement. I also confirmed the "Other (baseload)" group contains only BMRP technologies (ACT, biomass conversion, dedicated biomass, EfW) and every IMRP row is one of the three intermittent technologies — no reference-type mixing.

**Data-construction risks specifically checked:**
- *DST:* the hourly IMRP retains genuine 23- and 25-hour clock-change days; annual row counts (8,760/8,784; 4,441 for H2-2016; 4,655 for 2026-to-13-Jul) sum to exactly 87,984, so negative-hour counts are true hour counts. Confirmed.
- *Duplicates/double counting:* no duplicate (CfD_ID, date) keys (audit-verified; I re-checked the merge keys in the code — the year-level and date-level joins cannot multiply rows).
- *Zero-generation rows:* I found 1,988 rows entering `payment_flows()` with NaN reference price; all have zero generation and zero payment, so pandas' NaN-skipping sums introduce no revenue/top-up asymmetry. Harmless, as the audit claimed.
- *Partial years:* 2016/2026 flagged in every CSV; nothing is annualised; the window-misalignment footnote (A6a) is honest and immaterial.

This is the part of the report where I usually list numbers that failed to reproduce. Here there are none. The problems below are of a different kind: claims whose supporting computation is correct but whose framing or sampling basis is not.

---

## 3. MAJOR points (must fix)

### M1. The cross-round "re-rating" narrative in §6.4 is partly a price-base artefact (onshore and solar), and Table A1 mixes bases in a way that invites the wrong inference.

§6.4 states: "Onshore wind runs AR1 £82.04 → AR4 £42.47 → AR5 £52.29 → AR6 £50.90 → AR7 £72.24 (2024 base); solar AR1 £65.80 → AR4 £45.99 → AR5 £47.00 → AR6 £50.07 → AR7 £65.23 (2024 base). This V-shaped path (a decade of decline through AR4, then a post-crisis re-rating [27,26]) defines each vintage's distance from the market."

The "(2024 base)" tags are present, but the inference drawn — a post-crisis re-rating across technologies — does not survive putting the rounds on a common base. Using the deflator implied by the paper's own dual-basis AR7 offshore figures (65.45/91.20 = 64.23/89.49 = 0.7177):

- **Onshore AR7:** £72.24 (2024) ≈ **£51.8 (2012)** — statistically flat against AR5 (£52.29) and AR6 (£50.90). No re-rating.
- **Solar AR7:** £65.23 (2024) ≈ **£46.8 (2012)** — *below* AR6 (£50.07) and essentially back at AR5 (£47.00). A *decline*, not a re-rating.
- **Floating AR7:** £216.49 (2024) ≈ **£155.4 (2012)** vs AR6 £139.93 — a rise of ~11 %, not the ~55 % the unadjusted sequence suggests; §6.4's "more steeply" is an artefact of the base change.

Only offshore wind shows a genuine post-AR4 re-rating in constant prices (37.35 → 57.39 → ~64–65). The sentence "the post-2022 cost re-rating hit capital-intensive emerging technologies hardest" is likewise built on the unadjusted floating sequence.

Required: report Table A1 in a single price base (or in both), redo the §3 and §6.4 cross-round text on the common base, and re-word the "V-shaped path" claim technology by technology. Note also that the pipeline output `auction_strikes_by_round.csv` names its column `cw_strike_2012GBP_MWh` while its AR7 rows are in the 2024 base — a silent mislabel that will propagate to any reuse of the file; rename the column or add a basis column. To be clear: the paper's realized-gap analysis (Table A2, Figure 4) is unaffected, as §8(8) correctly notes, because it uses indexed nominal strikes from settlement. The problem is confined to the awarded-strike narrative — but that narrative is a highlighted result of §6.4.

### M2. The headline intensity-ratio range "1.6–2.2×" (abstract, highlights, §6.2, §7.1) rests at its upper end on years with 1–3 negative-price days, with no sample sizes reported and no capacity normalisation.

I counted the negative-price days underlying `negative_exposure.csv`: 2019 has **one** negative day (9 Dec 2019); 2021 has **three** (21 Oct, 7 Nov, 31 Dec); 2022 has seven; only 2020 (17), 2023 (18), 2024 (28) and 2025 (24) have material samples. The maximum of the headline range — 2.21, offshore 2021 — is the mean of three days (81.1, 88.8, 76.3 GWh) against a whole-year "other days" mean of 37.1 GWh. Two confounds are live in exactly those small-sample years: (a) all three 2021 negative days fall in Q4, the seasonal wind peak; and (b) the fleet grew within 2021, so late-year days mechanically carry more capacity than the annual mean of other days. Neither is discussed. Restricting to the four adequately-sampled years, the wind intensity range is roughly **1.57–1.98**, i.e. "1.6–2.0×", not "1.6–2.2×".

The mechanical channel itself is real and the direction of the result will survive, but this is the paper's central mechanism (it appears in the abstract, highlights, §6.1, §6.2, §7.1 — where the ratio is used to size revenue-at-risk — and §9). Required: (i) report the number of negative-price days per year in Table A3; (ii) either restrict the headline range to adequately-sampled years or attach dispersion/uncertainty to the per-year ratios; (iii) address the within-year capacity-growth and seasonality confounds — the cleanest fix is to compute the intensity ratio on capacity-normalised output (load factor) or on a within-quarter basis; (iv) the same small-n caveat applies to the solar range "0.4–1.4" (§6.2), whose endpoints are 2019 (one day) and 2020.

Suggestion (would also strengthen §6.1): the "arithmetically lowers generation-weighted capture" argument would be exact, rather than illustrative, if the paper reported the covariance identity — capture ratio = 1 + cov(w_t, p_t)/p̄ with w_t the normalised generation weights — computed on the hourly/unit-day data. The negative-day intensity ratio is one manifestation of that covariance; the identity is the whole of it, and it is computable from the data already in hand.

### M3. The repeated claim that intraday negative-hour counts run "1.4–2.1 times higher" than day-ahead counts is contradicted by the paper's own `negative_hours.csv`, and the MID series' incomplete coverage is not disclosed.

The claim appears three times (§1; §6.2 twice: "Intraday counts run 1.4–2.1 times higher" and "the intraday index goes negative 1.4–2.1 times more often"). From Table 3's own columns, the MID/IMRP ratio by year is: 2020: **1.76**; 2021: **4.06**; 2022: **3.02**; 2023: **2.14**; 2024: **1.55**; 2025: **1.44**; 2026*: 2.08 — and infinite in 2017–19, when the MID went negative while the day-ahead did not. "1.4–2.1" describes 2024–26 (and 2020); it excludes 2021–2023 entirely. Since the wedge between reference and intraday prices is used in §6.2's final paragraph as an economically meaningful quantity, the range must be stated correctly (e.g., "1.4–2.1× in the high-count years since 2024; larger, on small counts, before then") or the years specified.

Related and to be disclosed in the same place: after the zero-volume exclusion, the aggregated MID series covers only **91–97 %** of settlement periods in full years (e.g., 16,035 of 17,568 SPs in 2020; 16,993 of 17,520 in 2025 — my computation from the paper's own CSV columns `sp_MID`). The MID negative-hour counts are therefore lower bounds; a one-line coverage statement in §4 or Note A6(b) is needed. This does not threaten the qualitative cross-check, but a count series with 3–9 % of its observations missing should say so.

---

## 4. MINOR points

1. **§6.1:** "the two ratios never differ by more than 0.04 in any year from 2019" — the 2024 gap is 0.9249 − 0.8843 = **0.0406**. True after rounding to two decimals, false as stated. Write "by more than ~0.04" or "0.041".
2. **Figure 2 vs Table 3:** the bar labels use `.0f` formatting with round-half-to-even, so half-hour values print inconsistently against the table: 242.5 → "242", 116.5 → "116", 20.5 → "20", but 5.5 → "6", 29.5 → "30". Label the MID bars with one decimal (they are half-hour counts by construction) or annotate the SP counts.
3. **Table 4 footnote** "(2018 and 2020 rows are sums of the same table's technology rows)" is confusing — *every* row is such a sum (I verified all ten). Presumably this flags rows absent from RESULTS.md; delete or reword. Also, the £12.2 bn cumulative includes H2-2016 (£10.5 m) while Table 4 starts in 2017; add "including the partial year 2016" to the cumulative sentence.
4. **§6.3:** "the Investment Contract and AR1 vintages whose indexed strikes … had climbed above £150–£204/MWh" — AR1's 2024 generation-weighted strike is £143.45 (`realized_strike_vs_reference.csv`); it only exceeds £150 in 2025. Adjust the range or the year reference.
5. **§6.2:** "the minima have deepened" — the day-ahead minimum is non-monotone (−£51.52 in 2023, then −£23.77 in 2024 and −£32.17 in 2025). The sentence pairs each series' record from different years. Rephrase (e.g., "the deepest observations to date are …").
6. **§7.2:** "the negative-hour count grew faster than linearly outside crisis years (1 → 91 → 98 → 155 → 168 …)" — with five points and increments of +7, +57, +13 across 2023–2025, "convexity" is not established; the subsequent sentence's economic point (each negative hour costs the plant its own realized price) does not need it. Soften.
7. **Abstract:** "the AR4 vintage realized less than its merchant capture price in 2025" — §6.1 is explicit that the capture measure is the day-ahead value of the generation profile and *excludes* merchant/balancing/hedging outcomes; "merchant capture price" in the abstract contradicts that care. Use "realized capture price" or "reference-price capture".
8. **Figure 3:** in 2022 the net label (3,142) sits on top of a blue bar whose visual height is the market revenue (3,488), with the payback drawn below zero. Correct, but easy to misread; consider a net-total marker (dash/dot per bar) or a caption sentence ("2022 label is net of the below-axis payback"). Figure 4: 2026 partial-year points are not distinguished (Figure 1 uses open markers — apply the same convention), and the dashed mean-price line's 2026 value is a partial-year mean; say so in the caption.
9. **Figure 2 axis/caption:** the y-axis unit "(h)" is good SI practice; add to the caption that MID counts are negative SPs ÷ 2 *on a series with 91–97 % SP coverage* (ties to M3).
10. **§7.2:** "the trend is structural in the sense that it survives the post-crisis normalisation of price levels" — this is a mild out-of-sample claim from three post-crisis years. The descriptive framing elsewhere is exemplary; match it here ("has so far survived").
11. **Data availability:** the statement points to a project-internal path (`05-paper-workspaces/UK07-renewables-spv-credit/`). The pipeline is genuinely reproducible — pinned `requirements.txt`, SHA-256 manifest, and a byte-identical independent re-run in `audit/AUDIT.md` — but Energy Economics requires a persistent public location (e.g., Zenodo/OSF DOI or a public Git repository) named in the statement at submission. Please also state the archive will include the raw snapshots, since LCCC data update daily and future downloads will not match the manifest checksums.
12. **§4/Note A6(b):** the MID is described as "intraday market index"; one sentence on its construction (volume-weighted across the APX and N2EX MID providers, used in imbalance pricing) would help readers distinguish it from an intraday *auction* price.

---

## 5. Statistical and causal claims

The paper's discipline here is better than most in this literature: the capture-ratio decline is explicitly correlational (§6.1, §8(2)); 2022 is excluded from trend statements as a volatility artefact; causal interpretation is delegated to the cross-market literature; §7 is framed as institutional mapping, not estimation, and says so (§7 opening). I checked for smuggled causal or predictive claims and found only the two flagged above (M2's mechanical-channel framing, which is sound in direction but needs the covariance identity and sample sizes to be rigorous; and the "structural" sentence, minor point 10). The REPD extrapolation to the non-CfD fleet is flagged as an untested assumption in both §6.5 and §8(1), which is the right treatment. No hypothesis tests are conducted and none are claimed.

---

## 6. Recommendation

**Major revision.**

The empirical core is sound and, in my testing, fully reproducible: definitions match code, the DST/duplication/partial-year risks are handled and documented, and every number I traced — including all four main tables and five appendix tables — reproduces from the committed pipeline outputs, several of them re-derived independently from the processed data. The AR3 non-activation documentation and the vintage-level realized-gap panel are genuinely novel and are exactly the kind of contribution this journal publishes.

I nevertheless recommend major rather than minor revision because two of the three major points sit in the abstract and highlights: the "1.6–2.2×" mechanism range needs its sampling basis exposed and probably narrowed (M2), and §6.4's cross-technology "re-rating" narrative needs to be re-done on a common price base, which will change its sign for solar (M1). M3 is a straightforward text-versus-data correction. None of these requires new data or threatens the paper's central findings; I expect a revision to be acceptable, and I would be willing to review it.
