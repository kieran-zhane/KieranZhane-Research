# AUDIT — UK-8 scenario backtest (QA gate: pipeline claims G2 → G2 confirmed)

**Auditor:** independent QA agent (verification only; no pipeline or RESULTS.md edits made).
**Date:** 2026-07-15. **Basis:** full re-run of `02_clean.py → 03_analysis.py → 04_figures.py`
with the workspace `.venv` on the existing `data/raw/`, plus independent recomputation of
every headline statistic from the record-level CSV, independent re-digitisation of CBES
Chart 4.4, and external reconciliation against the Insolvency Service's own published tables.

---

## VERDICT: **CONFIRM WITH CORRECTIONS**

The pipeline is real, deterministic, and fully reproducible: **all 10 processed CSVs and all
3 figures are byte-identical on re-run, and every number in RESULTS.md reproduces exactly.**
The raw record-level data independently reconciles to the Insolvency Service's published
bulletin tables to the last digit. The digitised CBES chart is verified against the PDF; the
rank inversion (the headline finding) is genuine and survives every stress I applied — in
*direction*. However, the headline count definition contradicts the Insolvency Service's own
usage guidance (double-counted Administration-to-CVL cases and Moratoria are included), and
under the official definition the headline ρ weakens from −0.54 to −0.32 and one specific
supporting claim in RESULTS.md §3 reverses. This, plus a baseline pre-trend sensitivity and
two wording errors, must be corrected before G3. None of the corrections requires new data.

---

## 1. Reproduction — PASS (exact)

Re-ran the pipeline unchanged (`.venv/bin/python code/02_clean.py`, `03_analysis.py`,
`04_figures.py`; exit 0/0/0). Comparison against pre-run outputs:

- 10/10 `data/processed/*.csv` **identical** (byte-level diff).
- 3/3 `figures/*.png` **identical** (byte-level cmp).
- Every number in RESULTS.md verified against reproduced stdout/CSVs: aggregate expected
  60,718 / actual 79,547 / excess +18,829 (+31.0%); Spearman ρ(Late Action) = −0.536
  (p=0.2152), robustness window 2022Q2–2024Q4 ρ = −0.643 (p=0.1194); Early Action −0.536,
  No Additional Action −0.143 (p=0.760); Pearson −0.573 (p=0.178); intensity Spearman −0.255
  (p=0.307) / −0.238; DiD high×post = −0.1154 (SE 0.0748, p=0.1227, n=288; ex-bulk −0.1154,
  p=0.1226); shock dating (gas 2019 avg 2.333 p/kWh, elec 12.239; first ≥2× 2022Q2; gas peak
  2023Q1 6.925 = 2.97×; elec peak 2023Q4 27.898 = 2.28×); record counts (214,420 GB; 203,686
  E&W; 10,734 Scotland; 199,656 E&W after dropping partial 2026Q2; 902 = 41×22 panel rows);
  all sector-level percentages in §2 and both tables. **No discrepancy.**

## 2. CBES Chart 4.4 digitisation — verified; tolerance breach on 2 sectors (flagged HIGH per protocol trigger, impact: none on any reported statistic)

Independent re-digitisation performed with separate code: 6× render (pipeline used 4×),
independent gridline detection across the full plot width (10 gridlines, max linear-fit
error 0.34 px ≈ 0.02 pp), independent bar-top convention. Visual reading of the rendered
chart confirms sector order, axis (0–50 pp), legend colours, and the exposure shares printed
on the chart (0.43, 2.25, 1.94, 6.90, 1.25, 1.12, 0.04) — all as in RESULTS.md §0.

Sector-by-sector (pp; pipeline vs audit, Δ = pipeline − audit):

| CBES sector | EA pipe | EA audit | Δ | LA pipe | LA audit | Δ | NAA pipe | NAA audit | Δ |
|---|---|---|---|---|---|---|---|---|---|
| Manufacturing (coke & petrol) | 30.40 | 29.97 | +0.43 | 29.45 | 29.20 | +0.25 | 12.09 | 12.19 | −0.10 |
| Gas, steam, electricity & AC | 20.65 | 20.35 | +0.30 | 18.67 | 18.60 | +0.07 | 7.02 | 7.17 | −0.15 |
| Petrol & gas extraction, mining | 40.07 | 39.38 | **+0.69** | 46.25 | 45.59 | **+0.66** | 19.78 | 19.58 | +0.20 |
| Manufacturing (other) | 39.12 | 38.55 | **+0.57** | 39.35 | 38.76 | **+0.59** | 20.10 | 19.99 | +0.11 |
| Manufacturing (food) | 13.91 | 14.00 | −0.09 | 14.15 | 14.15 | 0.00 | 12.33 | 12.39 | −0.06 |
| Crop & animal production | 8.37 | 8.36 | +0.01 | 10.27 | 10.38 | −0.11 | 9.47 | 9.55 | −0.08 |
| Forestry & fishing | 7.57 | 7.58 | −0.01 | 8.21 | 8.36 | −0.15 | 8.13 | 8.15 | −0.02 |

Two sectors exceed the stated ±0.5 pp tolerance (max 0.69 pp), so this is flagged HIGH per
the audit protocol trigger. **Root cause identified and confirmed:** the pipeline's gridline
calibration strip (`02_clean.py::digitise_cbes_chart44`, rows 1100–1900 × cols 300–420 at 4×)
picks up a spurious "line" at the strip's top edge (y=1150) and assigns it **55 pp — a
gridline that does not exist** (the axis ends at 50). This tilts the least-squares scale to
12.617 px/pp vs the true 12.894 px/pp (−2.1%), inflating all digitised values proportionally
(≈ +1.5–2% of value, hence largest on the tallest bars). The pipeline's four other calibration
lines (25/15/5/0 pp) agree with the audit gridlines to <0.15 pp.

**Impact: none.** All downstream use is rank-based; the rank ordering of the seven sectors is
identical between pipeline and audit values in all three scenarios (verified), the minimum
adjacent Late Action gap is 2.06 pp (>> 0.7 pp), so ρ, every figure and every table are
unchanged. But the stated "±0.5 pp" precision is not met on 2 of 7 sectors.

**NGFS mapping (PDF p. 21): VERIFIED** — "the CBES scenarios take the NGFS Net Zero 2050,
Delayed Transition and Current Policies scenarios as a starting point", with the caveat in the
same paragraph that the CBES scenarios "are not identical to those produced by the NGFS".
RESULTS.md's hedge ("as operationalised by the Bank") is accurate; the manuscript must keep it.
Chart title/footnote (p. 43) confirm the variable is the cumulative 30-year impairment rate
minus year 0, as described.

## 3. Count definition (Administration-to-CVL / Moratorium) — MEDIUM-HIGH

The record-level README (`data/raw/record_level/README.txt`) states explicitly: companies
going through Administration→CVL "will therefore be included twice in these statistics", and
to count companies entering insolvency one should exclude `Administration to CVL` (and, for
the published Tables 1b/1c, `Moratorium` and bulk cases). The pipeline's `n_all` includes all
of these (4,042 Admin-to-CVL + 68 Moratorium E&W records to 2026Q1). Admin-to-CVL was
*higher* in the 2019 baseline year (530) than in crisis-window years (~221–479/yr), so the
inclusion is not neutral, and it is concentrated in larger-company sectors.

Verified reconciliation: applying the official filter to the record-level file reproduces the
published Table 1b totals **exactly for every year 2016–2025** and Table 1c section×year
counts **exactly (diff = 0 across all 22 sections × 5 years checked)**. So the wedge between
pipeline numbers and the official statistics is purely this definitional choice.

Recomputed headline under the official definition (ex-bulk, ex-Admin-to-CVL, ex-Moratorium):

| | pipeline def | official def |
|---|---|---|
| Aggregate excess, 2021Q3–2024Q4 vs 2019 | +18,829 (+31.0%) | +19,694 (**+33.4%**) |
| Spearman ρ, Late Action, n=7 | −0.536 (p=0.215) | **−0.321 (p=0.482)** |
| Spearman ρ, 2022Q2–2024Q4 window | −0.643 (p=0.119) | **−0.500 (p=0.253)** |
| Oil & gas extraction/mining % excess | +21.9% | **+36.3%** |
| Rest-of-economy benchmark | +32.7% | +34.8% |

The inversion **direction survives** in every variant, but: (i) the headline magnitude −0.54
is definition-dependent; (ii) RESULTS.md §3's supporting claim that oil & gas extraction/mining
came in "*below* the rest-of-economy benchmark" **reverses** under the official definition
(+36.3% vs +34.8%); (iii) the "excluding bulk-processed cases: ρ unchanged" robustness line is
near-vacuous — bulk cases exist only in 2016–2019Q1 (5,740 records; exactly 1 in 2019, 0 in
the window), so excluding them cannot move anything; the composition margin that actually
matters (Admin-to-CVL) was never tested.

## 4. Baseline sensitivity — MEDIUM

- **2017–2019 average baseline (requested check):** with the pipeline's own count definition
  the headline moves **+31.0% → +31.6%** (excess +18,829 → +19,094) — nominally robust, but
  this stability is an artifact: bulk cases (2,686 in 2017; 1,349 in 2018) inflate the 2017–18
  baseline under the pipeline definition. Under the official count definition the move is
  **+33.4% → +44.8%**, because official counts were rising steeply pre-COVID
  (14,570 → 16,051 → 17,170 over 2017→2019).
- 2019 is the *highest* pre-pandemic year, so a flat-2019 baseline is conservative relative to
  any backward average. It is **not** conservative relative to a trend counterfactual: a linear
  trend fitted to 2016Q1–2019Q4 and extrapolated over the window yields aggregate excess of
  only **+12.7%** (official def; +12.2% pipeline def). The +31.0% headline roughly halves
  under trend extrapolation.
- Seasonality: quarter-of-year-matched 2019 baseline gives +31.4% — no material seasonal bias
  (the window's 14 quarters cover Q1×3, Q2×3, Q3×4, Q4×4).
- The rank correlation is less exposed (a common trend shifts all sectors), but sector-specific
  pre-trends were not examined by the pipeline.

## 5. Code review — PASS with notes

- **SIC mapping:** the pipeline uses the Insolvency Service's own 1-digit letter (not its own
  5-digit→section derivation) — safe; audit derived sections from 2-digit divisions for all
  195,574 E&W records carrying both and found **0 inconsistencies**. The 2-digit→CBES-sector
  map (C19; D35; B05–09; C10–12; C13–33 ex 19; A01; A02–03) is division-correct.
- **CBES "Unknown":** exactly the 4,082 section-V (industry-not-captured) records; excluded
  from the CBES panel, consistent with V's exclusion from the section panel. Correct.
- **Duplicates:** 9 fully-duplicated record pairs in E&W ≤2026Q1 (~0.005%); these are also in
  the official published counts (reconciliation is exact including them). Immaterial.
- **Scotland:** excluded via `register_location == "England/Wales"` everywhere; consistent
  with the E&W framing; NI absence documented in BLOCKERS.md. Correct.
- **DiD:** specification is exactly as claimed — log(n+1), section & quarter FE (main effects
  of high/post absorbed correctly), high×post interaction, SEs clustered by section,
  2019Q1–2024Q4, n=288 = 12 sections × 24 quarters; terciles verified as the 6 highest-
  ({A,B,C,D,E,H}) and 6 lowest-intensity ({J,K,L,M,N,P}) sections on ONS 2019 values. Note:
  only 12 clusters — cluster-robust inference is fragile at that count; the estimate is
  presented as not significant anyway, so no overclaim.
- **Insolvency-type composition (CVL vs compulsory):** *not analysed by the pipeline* and not
  mentioned in RESULTS.md §5 beyond the CIGA window caveat. CVL share of E&W cases rose from
  68% (2019) to 87% (2021) / 84% (2022) as CIGA suppressed compulsory liquidations. Audit
  probes: CVL-only rank inversion ρ ≈ −0.2 (n=6; coke-&-petrol drops out — zero 2019 CVL
  baseline); compulsory-only, 2023–24 recovery window, ρ ≈ −0.04 (no inversion). The
  inversion is therefore CVL-led and its magnitude is composition-dependent. LOW-MEDIUM:
  a composition note/robustness belongs in the manuscript.
- **ONS intensity and QEP parses:** spot-checked against raw workbook cells — 2019 intensity
  row (A 8.10, B 5.75, C 7.23, …) and 2019 QEP quarterly prices (gas mean 2.3332, elec
  12.2387) match the processed tables exactly.

## 6. External ground truth — PASS (two checks, both reconciled)

1. **2023 quarterly/annual totals vs the Insolvency Service's own bulletin.** Published
   (Q4-2023 bulletin, gov.uk, checked live): 25,158 company insolvencies in E&W in 2023;
   May-2026 data tables (revised): 25,164, quarterly 5,957 / 6,403 / 6,007 / 6,797. The
   record-level file under the official definition reproduces **25,164 and every quarter
   exactly**. The pipeline's analysis definition gives 25,394 (+0.9%) — entirely the 221
   Admin-to-CVL + 9 Moratorium records (see §3). Raw data: verified authentic and complete.
2. **Sector check, Table 1c (Manufacturing, section C, 2023):** published 1,993; record-level
   official filter 1,993 — **exact**; (pipeline definition: 2,039). Full section×year grid
   2019/2021–2024 × A–V reconciles with zero differences under the official filter.

## 7. Claim-safety review of RESULTS.md — PASS with 2 wording corrections

- No causal claims (§5 states "Causal claims are deliberately avoided"); no significance
  overclaim (§3 explicitly: none significant at conventional levels, direction is the finding);
  n=7 and p-values stated everywhere, including in the Figure 2 annotation.
- Confounder caveats present and **dates verified accurate**: CIGA winding-up restrictions
  Jun 2020–Mar 2022 ✓; EBRS 1 Oct 2022–31 Mar 2023 ✓; EBDS Apr 2023–Mar 2024 with ETII
  top-up ✓; the 30-year-bank-book vs 3.5-year-small-company mismatch is stated (§5.3) ✓.
- **Error (fix):** §3 "The two CBES sectors with the *lowest* projected transition stress
  (crop & animal production +10.3 pp; food manufacturing +14.2 pp)" — false: the two lowest
  Late Action values are Forestry & fishing (8.2 pp) and Crop & animal (10.3 pp); food
  manufacturing is third-lowest. The Figure 2 caption repeats the error ("food manufacturing
  and agriculture (lowest projected stress)"). Say "two of the three lowest-stress sectors".
- **Error (fix):** §5.4 / BLOCKERS.md "industry missing for ~2.2% of E&W records" — actual:
  2.04% of the full E&W panel, 1.18% within the analysis window.
- §3's supporting sentence "both *below* the rest-of-economy benchmark" and the header-level
  framing must be conditioned on the count-definition robustness (see §3 above).

## 8. Licence / citation — PASS with mandatory manuscript statements

- Insolvency Service record-level data: **OGL v3** (stated in `record_level/Metadata.csv`) ✓.
  ONS environmental accounts and DESNZ QEP: OGL v3 ✓. All attributed in `references/verified.csv`.
- BoE CBES results PDF: **© Bank of England (p. 78), not OGL.** The digitised values are the
  authors' own measurements, not Bank-published figures. The manuscript **must**: (a) state
  that no machine-readable annex exists and the seven sector values were digitised by the
  authors from Chart 4.4 (p. 43) by colour segmentation with gridline calibration, with the
  honest precision bound (±1 pp, or ±0.5 pp after the calibration fix in Correction 2);
  (b) attribute "Source: Bank of England, Results of the 2021 CBES (May 2022), Chart 4.4,
  © Bank of England" and present re-plotted values (as Figure 2 does), **not** a reproduction
  of the chart image, unless BoE permission is checked; (c) keep the "as operationalised by
  the Bank / not identical to NGFS" hedge on the NGFS Delayed Transition mapping.
- Repo hygiene: the BoE PDF sits in `data/raw/` — fine locally, but it is not OGL; per
  PAPER-PROTOCOL §4 it must not be committed/redistributed in a public repo (manifest only).

---

## Discrepancy register

| # | Finding | Severity | Effect on headline |
|---|---|---|---|
| D1 | Digitised Chart 4.4 values exceed stated ±0.5 pp on 2 sectors (max 0.69 pp); root cause = spurious 55-pp calibration line → −2.1% scale bias | HIGH (per protocol trigger); impact nil — ranks identical, ρ unchanged | none |
| D2 | Headline counts include Admin-to-CVL (double-counted companies) + Moratorium, contra IS guidance; official definition: ρ −0.536→−0.321, oil&gas moves above rest-of-economy benchmark | MEDIUM-HIGH | magnitude weakens; one §3 supporting claim reverses; direction survives |
| D3 | "+31.0%" is flat-2019-baseline specific: 2017–19 avg → +31.6% (pipeline def) / +44.8% (official def); linear-trend counterfactual → +12.7% | MEDIUM | aggregate framing needs sensitivity statement |
| D4 | Ex-bulk robustness is vacuous (bulk cases only 2016–2019Q1); the relevant composition margin untested | MEDIUM | replace with Admin-to-CVL/Moratorium robustness |
| D5 | §3 + Fig 2 caption: "two sectors with the lowest projected stress" misidentifies food manufacturing (3rd-lowest; forestry is lowest) | LOW-MEDIUM | wording |
| D6 | CVL/compulsory composition shift (CIGA) not documented; inversion is CVL-led (compulsory-only 2023–24: ρ ≈ −0.04) | LOW-MEDIUM | caveat needed |
| D7 | "~2.2%" missing-industry share; actual 2.0% panel / 1.2% window | LOW | wording |
| D8 | BoE PDF not OGL; manuscript digitisation/attribution statements mandatory; PDF not redistributable | LOW (compliance) | manuscript requirement |

## Corrections required before G3

1. **Adopt the Insolvency Service count definition** (exclude bulk, Administration-to-CVL and
   Moratorium) as the headline — or dual-report both definitions — and restate: aggregate
   excess +19,694 (+33.4%); ρ(Late Action) = −0.32 (p=0.48), 2022Q2+ window −0.50 (p=0.25).
   Rewrite the §3 sentence claiming both top-projected sectors landed below the
   rest-of-economy benchmark (oil & gas is above it under the official definition).
2. **Fix the digitisation calibration** (restrict gridline detection to the plot area /
   drop the spurious 55-pp line); corrected values are in §2 of this audit. Alternatively
   restate precision as ±1 pp. Either way the ranks — and thus every reported statistic —
   are unchanged.
3. **Add baseline sensitivity** to RESULTS/manuscript: 2017–19 average and a pre-trend
   (linear 2016–19) counterfactual (+12.7%); state that the +31–33% headline is relative to a
   flat 2019 baseline in the highest pre-pandemic year.
4. **Fix wording:** "two lowest projected stress" (§3 and Figure 2 caption); "~2.2%" → 2.0%
   (1.2% in-window).
5. **Replace the ex-bulk robustness** with the composition robustness that binds
   (Admin-to-CVL/Moratorium; optionally CVL-only and compulsory-only rankings) and add a
   one-line CVL/compulsory composition caveat under §5 (CIGA mechanism).
6. **Manuscript licence statements** per §8 (BoE attribution + own-digitisation disclosure;
   OGL v3 acknowledgements for gov.uk/ONS data; no BoE PDF redistribution in the repo).

**G2 status: confirmed subject to the corrections above.** The dataset, pipeline and the
direction of the headline finding are verified; the specific magnitudes ρ = −0.54 / +31.0%
must not advance to a manuscript without corrections 1–4.
