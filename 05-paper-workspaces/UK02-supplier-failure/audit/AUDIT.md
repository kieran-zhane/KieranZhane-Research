# Independent QA Audit — UK-2 supplier failure (G2 claims in RESULTS.md)

**Auditor:** independent QA agent (verification-only pass; no code or RESULTS.md edited)
**Date:** 2026-07-15 · **Protocol:** `05-paper-workspaces/PAPER-PROTOCOL.md`
**Scope:** reproduction of 02→04 on the existing raw data; event-census verification (8 events + 3 classifications) against archived and live sources; independent cross-check of the everviz census extraction; statistical review (denominator, offset, covariate timing, collinearity, KM selection); external ground truth (NAO, Ofgem cap values); claim-safety and licences.

---

## VERDICT: **CONFIRM WITH CORRECTIONS**

The G2 claim is substantiated. Every headline number in RESULTS.md §1–§5 reproduces exactly from the committed code and raw data (processed tables and figure PNGs are byte-identical on re-run). The event census survives spot-verification against archived and live sources, and the two corrections the pipeline made against its secondary sources (Solarplicity→EDF; Toto 23-Oct-2019) are vindicated by Ofgem's own pages. The 2021–22 event count matches the NAO's published figures exactly. The core findings (extreme temporal concentration; cap-squeeze as the dominant population-hazard covariate) are robust to every sensitivity I ran.

However, three substantive corrections are required before the manuscript stage, and several minor ones. None reverses a conclusion; two of them move headline magnitudes.

---

## 1. Reproduction (PASS — exact)

Re-ran `02_clean.py`, `03_analysis.py`, `04_figures.py` in the workspace `.venv` on the existing `data/raw/`. Results:

- All six processed CSVs and all three figure PNGs are **byte-identical** (SHA-256) to the pre-run versions.
- Every number in RESULTS.md §1–§5 reproduces exactly: 56/51/5 events; by-year counts; 5,934,250 customers; 26/51; 214/4,998 = 4.28 %; p = 2.29 × 10⁻²²; rate ratio 23.2×; M1 gas HR 5.25 (1.98–13.97, p = 0.00089); M2a squeeze 2.82 (1.84–4.32, p = 1.8 × 10⁻⁶); M2 gas 0.08 / squeeze 11.47 (3.23–40.70, p = 0.00016) / cap dummy 3.60; M3 squeeze 6.21; KM 29 spells, 9 events, S(10) = 1.00/0.38/0.34, log-rank χ² = 12.58, p = 0.002; Cox age-only HR 0.836 (0.725–0.964, p = 0.0137).
- Quoted quarterly squeeze anchors reproduce: 2021 Q4 = −£1,058/yr (14 failures); 2023 Q1 = +£2,059/yr.
- Overdispersion note: computed Pearson χ²/df is 1.66 (M2a) and 1.84 (M2); RESULTS' "1.7–1.8" slightly rounds the lower value.

## 2. Event-census verification (PASS; 2 minor notes)

All 12 source pages are archived (HTTP 200, hashes in `SOURCES_ARCHIVE.csv`). Sampled 8 events + 3 classifications; every name/date/SoLR checked against the archived HTML, and Ofgem pages additionally against the live site (fetched during this audit; live pages match archives):

| event | pipeline row | verification |
|---|---|---|
| Bulb Energy | 24-Nov-2021, special administration, 1.7 m | CONFIRMED. choose.co.uk archive: SAR 24-Nov-2021; TES: 22-Nov (announcement — discrepancy already noted in row). **Note:** customer count 1.7 m (TES/BEUK) conflicts with NAO/choose.co.uk ≈1.6 m; conflict not recorded in `notes`. |
| GB Energy Supply | 26-Nov-2016, Co-operative Energy, 160,000 | CONFIRMED (EnergyScanner exact date/count/SoLR; Ofgem guidance page archived + live). |
| Solarplicity | 13-Aug-2019, **EDF** (ES/TES wrongly say SSE) | CONFIRMED — correction vindicated. Archived and live Ofgem press release: EDF appointed for 7,500 domestic + 500 business, effective 17-Aug-2019. |
| Toto Energy | **23-Oct-2019**, EDF, 134,000 (TES wrongly 18-Dec) | CONFIRMED — correction vindicated. ES: 23-Oct-2019; archived and live Ofgem release (pub. 26-Oct-2019): EDF, 134,000 domestic, effective 27-Oct. |
| Avro Energy | 22-Sep-2021, Octopus, 580,000 | CONFIRMED (ES/TES/AS exact; BEUK says 600,000 — minor count conflict, not noted). |
| Together Energy | 18-Jan-2022, British Gas, 176,000 | CONFIRMED (TES/ES/AS/BEUK all agree; Centrica page corroborates). |
| Rebel Energy | 1-Apr-2025, British Gas, ~80,000 dom. | CONFIRMED (archived + live Ofgem release dated 1-Apr-2025; Centrica: 84,000 domestic, switch 6-Apr; TES: 90,000 total — reconciles with the row's 80k dom + 10k non-dom note). |
| Tomato Energy | 5-Nov-2025, British Gas, ~15,000 | CONFIRMED (TES 05/11/2025; archived Ofgem release; Centrica). |

Classification checks (3): **CNG Energy** non-domestic ✓ (AS "41,000 non-domestic", ES "41,000 business", CH same); **National Gas and Power** non-domestic ✓ (ES "80 business"; note BEUK's table implies Nov-2016 for this supplier — outlier vs ES/TES Jul-2018; event is excluded from the domestic analysis so no impact); **Whoop Energy** domestic ✓ and correctly counted at its 50 domestic customers (ES: "50 domestic 212 business").

The "every 2021–22 event ≥2 sources" claim verifies: all 32 events in 2021–22 carry 3–5 sources (min 3), enforced by validation code in `01b_compile_events.py`.

## 3. Everviz census extraction (PASS externally; 1 caveat)

- The live everviz payload (`app.everviz.com/inject/-7wWeiqwF/`, fetched during this audit) is **byte-identical** to the archived `inject_-7wWeiqwF.js`, and the embedded `"csv"` field is exactly the extracted `ofgem_active_domestic_suppliers.csv` — the extraction is faithful and the payload is the Ofgem portal's own chart data.
- **70-peak independently confirmed:** NAO, *The energy supplier market* (June 2022): "The number of suppliers increased from 12 in December 2010 to 23 in May 2022, with a **peak of 70 suppliers in mid-2018**." The portal series shows 12 at Dec-10 and 70 at Mar-18/Jun-18 ✓ (23-vs-24 at spring 2022 is a one-supplier timing/definition difference — immaterial).
- **17 at 2025 Q4 — caveat:** internal to the portal series (Dec-25 = 17) and consistent with its trajectory, but Ofgem's *State of the Market* highlights (January 2026) states "22 active suppliers in the domestic gas and electricity retail markets" on a different counting basis. Not an error — the portal methodology (excl. white labels) is the paper's stated basis — but the manuscript should footnote the definitional difference to pre-empt a referee quoting the SoM number.

## 4. Statistical review

**(a) Concentration test & denominator — CORRECTION REQUIRED (moderate).**
The numerator (51 events) comes from the independently compiled event list and the denominator from Ofgem's census — appropriately independent constructions. The exact binomial conditional on total events *is* the correct exact conditional test for comparing Poisson intensities in/out of the window (equivalent to the Poisson exact conditional test), so the test choice is sound. **But** the census snapshot assigned to quarter Q is the *end-of-quarter* observation (Sep-21→2021Q3, Dec-21→2021Q4): the at-risk count for 2021 Q4 is 26 — a survivor count taken *after* the 14 failures of that quarter. This is look-ahead in the exposure. Re-running with start-of-quarter snapshots (audit computation, not committed):

| quantity | as published (end-of-Q) | start-of-Q sensitivity |
|---|---|---|
| window supplier-months | 214/4,998 = 4.28 % | 282/5,067 = 5.57 % |
| binomial p | 2.3 × 10⁻²² | 1.5 × 10⁻¹⁹ |
| rate ratio | 23.2× | 17.6× |
| M1 gas HR | 5.25 | 4.67 |
| M2a squeeze HR | 2.82 | 2.56 |
| M2 joint squeeze HR | 11.47 | 9.16 |

Conclusions are unchanged, but the published numbers sit at the flattering end of an undisclosed convention. **Required:** disclose the snapshot convention, and either switch to start-of-quarter (or mid-quarter average) exposure or report this sensitivity in Robustness. Also note the Aug-2021–Feb-2022 window was chosen after inspecting the data; the one-sided p-value should be presented as descriptive, not confirmatory.

**(b) Poisson offset & covariate timing — minor caution.**
Offset log(active) is correctly specified. The cap wholesale allowance is set in advance of the period (no look-ahead on the allowance side). The market wholesale cost — and hence the squeeze — is the *same-quarter* mean of monthly day-ahead prices: contemporaneous association, with mild within-quarter look-ahead (an October failure is regressed on the Q4 mean including November–December prices). This is fine for a hazard-association claim but **not** for the "predicting/early-warning" framing of the working title: no model here uses only information available before the failure quarter. The manuscript must either add lagged-covariate specifications or frame the results as contemporaneous hazard association.

**(c) Joint-model gas reversal — PASS.**
Audit-computed collinearity on the model sample: corr(gas, squeeze) = 0.32; VIFs 1.2–1.4. The M2 sign reversal is **not** a collinearity artifact — it is genuinely identified by post-2022 quarters combining high gas prices, large positive allowances and zero failures. RESULTS.md frames M2 as a "mediation check" with the gradient "absorbed" — correct conditional-interpretation framing, no sign-discovery claim. Keep it that way in the manuscript; do not present gas HR 0.08 as a protective effect, and note M3 (neg. binomial) attenuates the gas term to non-significance.

**(d) KM subsample — PASS with caveat retained.**
29 spells = 9 failures with Wikipedia entry years + 20 hand-picked notable survivors/trade-exits. The selection direction (crisis casualties under-represented; population model designated primary) *is* stated in RESULTS §4/§5 and BLOCKERS §1. One additional bias the manuscript should state: survivors enter via Wikipedia notability, which correlates with size and incumbency, so the incumbent-cohort survival advantage is partly a notability artifact. The log-rank p = 0.002 should stay descriptive.

## 5. External ground truth (2 checks)

- **NAO failure count — EXACT MATCH.** NAO (June 2022): "Since July 2021 there have been **28 failed suppliers** which have gone through the SOLR process" plus Bulb (~1.6 m customers) in special administration; ~4 m customers total. Pipeline: exactly 28 SoLR events Aug-2021–Feb-2022 (incl. non-domestic CNG, MA, Xcel) + Bulb SAR = 29 exits. Customer magnitudes consistent (note the Bulb 1.7 m vs 1.6 m source conflict above).
- **Cap wholesale allowance vs published cap — BASIS FINDING (correction required, moderate).** Published cap levels: Apr-2019 £1,254; Oct-2021 £1,277 (Ofgem press releases, DD typical consumption at the *then* TDCVs). The portal series used by the pipeline shows £1,159 and £1,216 for the same periods — i.e. the portal restates all cap periods at the **current** typical consumption values (2,700 kWh elec / 11,500 kWh gas). The pipeline computes the market-cost side of the squeeze at **2.9 MWh / 12.0 MWh**, so the squeeze mixes consumption bases, and BLOCKERS.md §5's justification ("matching the TDCVs used for most cap periods") has it backwards. Audit sensitivity at a consistent 2.7/11.5 basis: 2021 Q4 squeeze −£1,058 → −£975; 2022 Q3 −£1,034 → −£925; 2023 Q1 +£2,059 → +£2,107 (≈8 % smaller shortfalls; per-£500 HRs rescale accordingly). Direction and significance unaffected. **Required:** recompute the market wholesale cost at 2.7/11.5 (the flagged one-line change in `02_clean.py`), or rescale the allowance to the contemporaneous TDCV basis, and correct the BLOCKERS.md note.

## 6. Claim-safety & licences

- **"Kills" language:** the causal working title of the time (since withdrawn, see README.md) and RESULTS §3's "high wholesale prices only kill when the cap has not yet caught up" are causal framings. The design is an observational population-hazard association with n = 40 quarters and one dominating episode; the manuscript must use hazard-association framing throughout ("associated with", "hazard ratio"), reserving causal language at most for the mechanism discussion.
- **Title–content mismatch:** `ofgem_spark_dark_spreads.csv` is downloaded but **no spark-spread variable appears in any model**; the analysis uses the gas day-ahead level and the cap squeeze. Either add a spark/margin covariate or retitle — a referee will notice.
- **Ofgem data:** Crown copyright under the Open Government Licence (Ofgem copyright page verified live) — reuse and redistribution with attribution is fine; the everviz payloads are the portal's own chart data.
- **Archived third-party HTML** (`data/raw/sources/`: theenergyshop, energyscanner, aquaswitch, choose.co.uk, businessenergyuk, centrica) is copyrighted content archived for verification. Fine as a local research archive; **must not be pushed to a public repo** (protocol §4 — manifests, not payloads). Wikipedia-derived entry years: CC BY-SA, attribute in the data-availability statement.
- **Protocol rule 1 gap (minor):** the palette-validation numbers in RESULTS §6 (min ΔE 22.7 / 37.2) are claimed as "computed" but no code in `code/` computes them. Audit re-derivation (Machado et al. 2009, severity-1 matrices, CIE Lab): both values are **correct** — 22.7 is the protan minimum of the {blue, vermillion, purple, grey} set and 37.2 the protan minimum of the Fig 2 set — but the "Fig 1 set" label is loose (purple appears only in Figure 3) and the validation script should be added to `code/` or the claim reworded.

## Corrections required (before G3)

| # | severity | correction |
|---|---|---|
| C1 | **Moderate** | At-risk denominator: disclose the end-of-quarter census convention; move to start-of-quarter (or mid-quarter average) exposure or add the sensitivity table (4.28 %→5.57 %; 23.2×→17.6×; M2 squeeze 11.47→9.16) to Robustness. |
| C2 | **Moderate** | TDCV basis: compute market wholesale cost at 2,700 kWh/11,500 kWh to match the portal's restated allowance series (squeeze magnitudes shrink ≈8 %); fix the reversed justification in BLOCKERS.md §5. |
| C3 | **Moderate (framing)** | Manuscript: hazard-association framing (no "kills"/causal claims); do not present M2 gas HR < 1 as protective; either use spark spreads in a model or drop them from the title; frame the concentration p-value as descriptive (post-hoc window). |
| C4 | Minor | RESULTS §1 narrative: "peak 70 (2018 Q2/Q3)" and "40 at 2016 Q1" use a different quarter-labelling than the code (which puts the 70s at 2018 Q1/Q2 and 43 at 2016 Q1; 40 is the Dec-2015 snapshot). Make narrative and code conventions consistent. |
| C5 | Minor | Record the Bulb customer-count conflict (1.7 m vs NAO's ~1.6 m) in the event row `notes`; likewise Avro 580k vs BEUK 600k. |
| C6 | Minor | Add the palette ΔE computation to `code/` (or reword "computed"); fix the "Fig 1 set" label. |
| C7 | Minor | Footnote the definitional difference vs Ofgem SoM Jan-2026's "22 active domestic suppliers"; keep archived third-party HTML out of any public repo. |

**Audit artefacts:** sensitivity scripts retained in the session scratchpad (not committed to the workspace); the workspace venv was left as found; no file under `code/`, `data/`, or RESULTS.md was modified.
