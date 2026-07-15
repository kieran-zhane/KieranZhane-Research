# UK-11 Independent QA Audit — G2 gate

**Auditor:** independent verification agent (check, don't trust) · **Date:** 2026-07-15
**Scope:** RESULTS.md + `data/processed/analysis_summary.json` against `code/` and `data/raw/`, per PAPER-PROTOCOL.md.
**Method:** full re-run of `02_clean.py` → `03_analysis.py` → `04_figures.py` in an isolated scratch copy on the existing raw data; independent (openpyxl/pandas, parser-independent) hand-parses of raw XLSX editions; geography-code sweeps across all editions; re-download of ground-truth files from gov.uk with checksum comparison. The workspace itself was not modified except for this `audit/` directory.

---

## VERDICT: **CONFIRM G2 — WITH CORRECTIONS**

Every headline number in RESULTS.md reproduces **bit-identically** (all six processed CSVs, `analysis_summary.json`, and all three PNGs from the re-run are byte-identical to the stored versions), both external ground truths verify against the published files independently of the pipeline, and the two hand-checked LAs match the raw editions exactly. The corrections required are documentation-level and manuscript-stage caveats; none changes any reported number. G2 ("results-real") is genuinely met.

---

## 1. Reproduction (exact)

Re-ran 02→04 with the workspace venv (Python 3.13.11, pinned `requirements.txt`) in a scratch directory on the existing raw data.

| Output | Comparison vs stored |
|---|---|
| eco_cumulative_la.csv, eco_flows_la_year.csv, fuel_poverty_la_year.csv, possessions_la_year.csv, la_static.csv, analysis_panel.csv | **byte-identical** |
| analysis_summary.json | **byte-identical** |
| Figure_1.png, Figure_2.png, Figure_3.png | **byte-identical** |

All RESULTS.md numbers checked against the reproduced JSON/stdout:

- Selection: r(IMD, cumECO Dec-2021) = 0.6967 ✓ ("0.70"); r(FP2019) = 0.5081 ✓; quintile means 56.96 / 76.49 / 88.35 / 119.02 / 198.91 ✓; Q5/Q1 = 3.49 ✓ ("3.5×").
- B1: b = −1.7587, se = 0.3146, p = 2.28e−08, N = 1,776, R² = 0.8577 ✓.
- B2: b = +0.0119, se = 0.0080, p = 0.1353, N = 1,480 ✓.
- B3 placebo lead: b = −0.0083, se = 0.0090, **p = 0.3553**, N = 1,184 ✓.
- C1: −0.5229 (se 0.0818), R² = 0.378 ✓; C2: −0.0596 (se 0.0325, p = 0.0668), R² = 0.867 ✓.
- D1: −0.0255 (p = 0.864), N = 2,066 ✓; D2: −0.0419 (p = 0.145), N = 2,064 ✓.
- E: medians 6.41/4.93 ✓; persistence r = 0.778 ✓; IMD b = −0.287 (p = 0.0008) ✓; FP2019 b = +0.186 (p = 0.134) ✓; joint F = 5.875 ✓ ("5.9").
- Figure 2 slopes: raw −0.0523, residualised −0.0060 ✓ (consistent with C1/C2 ÷10).
- Figure 3 / event table: all 12 cells match to reported rounding ✓.
- Figure 1 annotations: median 103.2 → "103", max Bradford 602.5 → "602" (Python round-half-even, matches figure), min Isles of Scilly 0 ✓.
- Data-assembly counts: eco_cumulative 2,368 rows ✓; flows 2,072 ✓; FP 2,368 ✓; panel 2,664 ✓; MoJ raw 528,532 rows ✓; GHG total 49,355 ✓ (also cross-corroborated by the England GHG column of HEE 2025-edition T1.4 = 49,355).

## 2. Hand-checks from raw XLSX (parser-independent)

**Birmingham (E08000025), large.** Cumulative ECO read cell-by-cell from all 8 editions: 79,690 / 92,169 / 114,123 / 136,857 / 144,182 / 160,940 / 186,346 / 194,962 — matches pipeline exactly; hand-differenced flows (12,479; 21,954; 22,734; 7,325; 16,758; 25,406; 8,616) match `eco_flows_la_year.csv` exactly.

**Rutland (E06000017), small.** Cumulative 748 / 796 / 925 / 1,023 / 1,056 / 1,096 / 1,132 / 1,155; flows (48; 129; 98; 33; 40; 36; 23) — exact match.

**The one negative cell:** Oxford (E07000178), 2019 flow = −2 (cumulative 2,687 → 2,685, a downward revision in the 2019 edition), floored at 0. It is the only negative cell in 2,072 (0.048%, matching the "0.05%" claim). Consequence: the reported England 2019 flow of 179,129 is the **post-flooring** sum; the raw edition difference is 179,127 (see correction R2).

**North Yorkshire aggregation (harmonisation hand-check).** HEE 2021 edition: sum of the 7 predecessor districts = 22,871 = pipeline value for E06000065 ✓. FP 2019 data year: summed households 273,776 and fuel-poor households 40,103 → 14.6481%, matching the pipeline's recomputed rate exactly ✓ (counts summed, rates recomputed — correct method).

**MoJ spot-check.** Birmingham 2023: mortgage claims 436, landlord (Private+Social+Accelerated) 2,315 — exact match to `possessions_la_year.csv`.

## 3. Harmonisation audit (April-2023 LADs)

The SUCCESSOR map was checked entry-by-entry against the known 2019–2023 reorganisations: BCP (3→E06000058), Dorset (5→E06000059), East/West Suffolk (2+2→E07000244/245), Somerset W&T then Somerset UA (E07000190/191/246 + Mendip/Sedgemoor/South Somerset → E06000066), Buckinghamshire (4→E06000060), North/West Northamptonshire (4/3→E06000061/62), Cumberland / Westmorland & Furness (3/3→E06000063/64), North Yorkshire (7→E06000065). **All correct.**

Code-vintage sweep of every edition (raw codes → mapped codes; predecessor/successor co-occurrence; orphans; missing):

| Source | Raw codes | Mapped | Verdict |
|---|---|---|---|
| HEE 2018 ed | 326 | 296 | clean (41 predecessors used) |
| HEE 2019 ed | 317 | 296 | clean |
| HEE 2020 ed | 314 | 296 | clean |
| HEE 2021/2022 ed | 309 | 296 | clean |
| HEE 2023/2024/2025 ed | 296 | 296 | clean (2025 uses E08000038/39, mapped) |
| FP 2019 data | 314 | 296 | clean |
| FP 2020 data | 309 | 296 | clean |
| FP 2021–2024 data | 296 | 296 | clean |
| **FP 2017 & 2018 data** | 326 | 296 | **6 orphans — see R1** |
| IMD 2019 | 317 | 296 | clean |
| MoJ LA CSV | 340 | 296 | clean (see below) |

- **No predecessor+successor co-occurrence within any annual snapshot** → no double counting in the ECO cumulative tables, FP tables, or IMD.
- **MoJ**: predecessor and successor codes do co-occur within the long quarterly file, but they **partition by quarter** (verified for the April-2023 transition: North Yorkshire districts appear 2023 Q1 only; E06000065 appears Q2–Q4 only), so summing after mapping is correct — no double counting.
- **Household denominator**: Census 2021 TS041 (Nomis TYPE424) has exactly 296 unique England rows, no duplicates, taken once per LA — **no denominator double counting is possible by construction**. Note the Nomis extract uses E08000016/E08000019 for Barnsley/Sheffield (pre-relabel style); the pipeline's E08000038/39→E08000016/19 relabel-mapping is therefore internally consistent, though the panel's codes for these two LAs are the pre-2023 GSS codes (cosmetic; see R6).
- **Finding R1 (the one real gap):** the FP 2019-edition (2017 data) and 2020-edition (2018 data) files use **pre-2013/14 GSS codes** for six areas — Northumberland E06000048, Gateshead E08000020, East Hertfordshire E07000097, St Albans E07000100, Stevenage E07000101, Welwyn Hatfield E07000104 (names verified in the raw files). These 1:1 relabels (→ E06000057, E08000037, E07000242, E07000240, E07000243, E07000241) are absent from SUCCESSOR, so those 6 LAs have missing fp_rate in panel years 2017 and 2018 (verified: exactly those 6 codes are NaN in both years). **Zero effect on any regression or headline number** (all regressions are LILEE 2019–2024; descriptive England rates are computed pre-merge and include these rows), but the coverage claim "296 LADs × 8 years" is not true at the joined-panel level for the two LIHC years.

## 4. External ground truth (independent of the pipeline)

1. **All 20 raw files match `MANIFEST.md` sizes and sha256 prefixes** exactly.
2. **England cumulative ECO to Dec 2025 = 3,641,293.** Read directly (independent parse) from the England row of Table 1.4 of `hee_detailed_tables_2025ed_mar2026.xlsx`; the file itself was **re-downloaded from the gov.uk asset URL during this audit and is byte-identical (sha256 `e2ea42ec…`) to the manifested copy**. The pipeline's 296-LA sum equals the published England row exactly. ✓
3. **England 2024 fuel poverty = 2,472,012 / 24,845,794 = 9.949418%.** Read directly from the published "All households" row of Table 1 of the 2026-edition sub-regional file; also re-downloaded from gov.uk, byte-identical (sha256 `3716dbf2…`). The pipeline's LA sums equal the published England numerator and denominator **exactly** (not just to rounding). ✓

## 5. Econometric review

**Verified sound:**
- B1/B2/B3/D specifications include both `C(la_code)` and `C(year)` FE; SEs cluster-robust by LA (296 clusters) as claimed.
- LILEE restriction correctly applied: N = 1,776 = 296 × 6 (data years 2019–2024, all tagged LILEE, none missing); B2 N = 1,480 = 296 × 5 (2020–24, lag drops 2019); B3 N = 1,184 = 296 × 4 (2020–23). The metric filter can never splice LIHC in: 2019–2024 rows are 100% LILEE.
- **The placebo is a genuine lead**: `shift(-1)` within LA on year-sorted data, i.e. flow(t+1) regressed on fp_rate(t), controlling flow(t−1→t) — not mislabelled (verified on Birmingham's row alignment).
- B1's lag is well-defined for 2019 (Dec-2018 cumulative from the 2018 edition), so no silent sample loss.
- D-sample Ns fully explained: 2,072 minus Isles of Scilly (6 missing landlord / 6 mortgage LA-years), Melton 2020 and City of London 2023 (mortgage) → 2,066 / 2,064.
- IMD for merged LAs is an unweighted predecessor mean — disclosed in RESULTS (honesty item 3); verified for North Yorkshire (14.636).
- IV rejection (Section E) is the right call and is honestly reported.

**Cautions the manuscript MUST state (none blocks G2):**
- **E1 — Partially mechanical outcome.** LILEE fuel poverty is defined on income **and** the dwelling's fuel-poverty energy-efficiency rating (below Band C). ECO measures raise that rating, so retrofits can remove households from LILEE fuel poverty **by definition**. B1 therefore partly captures an accounting/targeting identity of the policy metric, not (only) a hardship outcome. Relatedly, sub-regional LA fuel-poverty figures are model-based small-area estimates whose inputs include dwelling-stock/EPC characteristics — the outcome is itself partly modelled on the same physical changes the treatment produces. The manuscript must frame B1 as "effect on the official fuel-poverty metric," distinct from financial-distress outcomes (which are the possessions nulls).
- **E2 — TWFE with continuous, cumulative, staggered-intensity treatment.** Under heterogeneous or dynamic effects, the TWFE coefficient is a weighted average of many 2×2 comparisons with possibly negative weights (Goodman-Bacon 2021; de Chaisemartin & D'Haultfœuille 2020; continuous-treatment version: Callaway, Goodman-Bacon & Sant'Anna). With a cumulative stock regressor the coefficient also mixes short- and long-run responses. The manuscript must acknowledge this and ideally add a heterogeneity-robust check (e.g. dCDH estimator, or an event-study around large delivery episodes) rather than rely on the single lead placebo.
- **E3 — Placebo is flow-based; treatment is stock-based.** The lead test uses annual flows while B1 uses the cumulative stock; with delivery persistence r = 0.778 across waves, the lead test has limited power against slow-moving targeting-on-trends. Say so.
- **E4 — "First-stage F" naming.** F = 5.9 is the model F of regressing the ECO3→ECO4 delivery shift on baseline fuel poverty + IMD — a relevance/confounding diagnostic for a candidate shifter, not a literal IV first-stage F (treatment on excluded instrument). The conclusion (weak + exclusion-violating, IV rejected) is unaffected, but the manuscript should describe the statistic precisely and not call it a first-stage F.
- **E5 — Fixed 2021 denominator** (disclosed): differential household growth 2013–2025 slightly distorts intensity levels across LAs; within-LA identification limits but does not remove this.
- **E6 — Edition-differencing** (disclosed): revisions land in publication years; ECO3/ECO4 phase boundaries misalign with calendar flows by one quarter (attenuating, as RESULTS notes).
- **E7 — Long-difference attenuation is the honest headline.** The collapse from −0.52 to −0.06 pp per 10 measures/1,000 hh under two baseline controls is itself the paper's strongest evidence that cross-sectional associations are dominated by targeting + mean reversion; the manuscript should lead with the conservative estimate, as RESULTS already does.

## 6. Claim-safety review of RESULTS.md

Language is generally exemplary: selection shown first, "associated with" phrasing, IV explicitly "not reported as causal," Figure 3 explicitly "descriptive support for B1, not standalone causal proof."

Two wording items:
- **"Pre-ECO4 paths are flat and parallel"** overstates slightly: the bottom-quartile path moves +0.31 → −0.12 → 0.00 over 2019–21 (a 0.43 pp swing, ~10% of the later top-quartile divergence). "Approximately flat and parallel relative to the post-2022 divergence" is accurate; the manuscript should add a formal pre-trend statement (e.g. joint test of pre-2022 leads).
- The B1 "Interpretation" sentence is fine as association language but should, at manuscript stage, carry the E1 caveat in the same breath.

## 7. Licence check

- **DESNZ HEE detailed tables, DESNZ sub-regional fuel poverty, MoJ possession statistics, MHCLG IMD 2019, GHG voucher release:** landing pages verified during this audit to carry **Open Government Licence v3.0**. Redistribution and reuse permitted with attribution — holding the raw files in `data/raw/` is compliant; the workspace is not a git repository, so the protocol's no-bulk-data-in-git rule is not in play.
- **ONS Census 2021 TS041 via Nomis:** Crown copyright (confirmed on Nomis terms page); ONS census outputs are released under OGL v3. Nomis terms permit API extraction.
- **Gap:** neither MANIFEST.md nor RESULTS.md carries the required attribution statements. Add to the manuscript/data note: "Contains public sector information licensed under the Open Government Licence v3.0" and "Source: Office for National Statistics licensed under the Open Government Licence v.3.0" (Census/Nomis).

## 8. Required corrections (before G3)

| # | Severity | Item | Fix |
|---|---|---|---|
| R1 | Moderate (documentation; zero effect on results) | Six pre-2013/14 GSS relabels missing from SUCCESSOR → FP data years 2017–18 lose Northumberland, Gateshead, East Herts, St Albans, Stevenage, Welwyn Hatfield in the joined panel; "296 LADs × 8 years" overstates joined coverage for the two LIHC years | Add the 6 one-to-one entries (E06000048→E06000057, E08000020→E08000037, E07000097→E07000242, E07000100→E07000240, E07000101→E07000243, E07000104→E07000241) and re-run, or amend the coverage line in RESULTS.md |
| R2 | Minor | England 2019 flow reported as 179,129 is the post-flooring sum; the raw edition difference is 179,127 (Oxford −2) | State "after flooring" or report 179,127 |
| R3 | Minor | Possessions coverage "296 LADs × 2017–2025" — actually 2,657/2,664 LA-years (Isles of Scilly mostly absent; Melton 2020, City of London 2023 mortgage) | Amend wording; regression Ns already correct |
| R4 | Minor | "joint F = 5.9 — a weak instrument" / JSON key `E_first_stage_F` mislabels a shifter-relevance diagnostic as an IV first-stage F | Rename/describe precisely at manuscript stage |
| R5 | Minor | "Pre-ECO4 paths are flat and parallel" | Soften + formal pre-trend test at manuscript stage |
| R6 | Cosmetic | Panel uses pre-relabel codes E08000016/E08000019 for Barnsley/Sheffield while claiming April-2023 boundaries | Footnote that codes follow the Census TS041 extract |
| R7 | Minor (compliance) | No OGL/ONS attribution statements in workspace | Add to MANIFEST.md and manuscript |
| — | Required at manuscript stage | Econometric cautions E1–E7 (esp. E1 mechanical-outcome and E2 TWFE-heterogeneity) | Must appear in Methods/Robustness/Discussion |

**Gate decision: CONFIRM G2 with the corrections above.** All computed results are real, reproducible to the byte, and externally anchored; no headline claim changes under any required correction.
